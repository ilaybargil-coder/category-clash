"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { useRouter } from "next/navigation";
import AppIcon from "@/components/AppIcon";
import { ArrowLeftIcon } from "@/components/icons";
import { useViewportHeight } from "@/hooks/useViewportHeight";
import {
  ApiError,
  getSurveyQuestions,
  getToken,
  getUser,
  submitSurveyGuess,
  type SurveyQuestion,
} from "@/lib/api";
import { playAccept, playReject } from "@/lib/sfx";

const STRIKE_LIMIT = 3;

interface RevealedSlot {
  canonical: string;
  points: number;
}

interface RoundMessage {
  text: string;
  tone: "success" | "warning" | "error";
}

export default function SurveyPage() {
  useViewportHeight();

  const router = useRouter();
  const inputRef = useRef<HTMLInputElement>(null);
  const loadedRef = useRef(false);
  const strikeTimerRef = useRef<number | null>(null);
  const [questions, setQuestions] = useState<SurveyQuestion[]>([]);
  const [question, setQuestion] = useState<SurveyQuestion | null>(null);
  const [revealedSlots, setRevealedSlots] = useState<Record<number, RevealedSlot>>({});
  const [score, setScore] = useState(0);
  const [strikes, setStrikes] = useState(0);
  const [draft, setDraft] = useState("");
  const [busy, setBusy] = useState(false);
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState<string | null>(null);
  const [roundMessage, setRoundMessage] = useState<RoundMessage | null>(null);
  const [strikeFlash, setStrikeFlash] = useState(false);

  const loadQuestions = useCallback(async () => {
    if (!getToken() || !getUser()) {
      router.replace("/");
      return;
    }

    setLoading(true);
    setLoadError(null);
    try {
      const availableQuestions = await getSurveyQuestions();
      if (availableQuestions.length === 0) {
        throw new Error("עדיין אין שאלות זמינות במצב הסקר");
      }
      setQuestions(availableQuestions);
      setQuestion(availableQuestions[0]);
      setRevealedSlots({});
      setScore(0);
      setStrikes(0);
      setDraft("");
      setRoundMessage(null);
      requestAnimationFrame(() => inputRef.current?.focus({ preventScroll: true }));
    } catch (cause) {
      if (cause instanceof ApiError && cause.status === 401) {
        router.replace("/");
        return;
      }
      setLoadError(cause instanceof Error ? cause.message : "לא הצלחנו לטעון את שאלות הסקר");
    } finally {
      setLoading(false);
    }
  }, [router]);

  useEffect(() => {
    if (loadedRef.current) return;
    loadedRef.current = true;
    void loadQuestions();
  }, [loadQuestions]);

  useEffect(() => {
    return () => {
      if (strikeTimerRef.current !== null) {
        window.clearTimeout(strikeTimerRef.current);
      }
    };
  }, []);

  const revealedIndices = Object.keys(revealedSlots).map(Number);
  const allRevealed = Boolean(
    question && revealedIndices.length >= question.slot_count
  );
  const outOfStrikes = strikes >= STRIKE_LIMIT;
  const roundEnded = allRevealed || outOfStrikes;
  const highScore = Boolean(
    roundEnded && question && question.max_points > 0 && score / question.max_points >= 0.8
  );

  function resetRound(nextQuestion: SurveyQuestion) {
    setQuestion(nextQuestion);
    setRevealedSlots({});
    setScore(0);
    setStrikes(0);
    setDraft("");
    setRoundMessage(null);
    setStrikeFlash(false);
    requestAnimationFrame(() => inputRef.current?.focus({ preventScroll: true }));
  }

  function chooseAnotherQuestion() {
    if (!question || busy || questions.length < 2) return;
    const alternatives = questions.filter((item) => item.id !== question.id);
    const nextQuestion =
      alternatives[Math.floor(Math.random() * alternatives.length)];
    resetRound(nextQuestion);
  }

  function replayQuestion() {
    if (question && !busy) resetRound(question);
  }

  function animateStrike() {
    setStrikeFlash(false);
    requestAnimationFrame(() => setStrikeFlash(true));
    if (strikeTimerRef.current !== null) {
      window.clearTimeout(strikeTimerRef.current);
    }
    strikeTimerRef.current = window.setTimeout(() => {
      setStrikeFlash(false);
      strikeTimerRef.current = null;
    }, 520);
  }

  async function submitGuess(event: React.FormEvent) {
    event.preventDefault();
    const text = draft.trim();
    if (!text || !question || busy || roundEnded) return;

    setBusy(true);
    setRoundMessage(null);
    try {
      const result = await submitSurveyGuess(question.id, text, revealedIndices);

      if (result.already_revealed) {
        setRoundMessage({ text: "כבר גילית את זה", tone: "warning" });
      } else if (result.matched) {
        if (result.slot_index === null) {
          setRoundMessage({ text: "התשובה התקבלה, אבל לא הצלחנו לחשוף אותה", tone: "error" });
        } else if (revealedSlots[result.slot_index]) {
          setRoundMessage({ text: "כבר גילית את זה", tone: "warning" });
        } else {
          setRevealedSlots((current) => ({
            ...current,
            [result.slot_index!]: {
              canonical: result.canonical ?? text,
              points: result.points,
            },
          }));
          setScore((current) => current + result.points);
          setRoundMessage({
            text: `${result.canonical ?? text} — ${result.points}+ נקודות`,
            tone: "success",
          });
          playAccept();
        }
      } else {
        setStrikes((current) => Math.min(STRIKE_LIMIT, current + 1));
        setRoundMessage({ text: "לא על הלוח — נסו שוב", tone: "error" });
        animateStrike();
        playReject();
      }

      setDraft("");
      requestAnimationFrame(() => inputRef.current?.focus({ preventScroll: true }));
    } catch (cause) {
      setRoundMessage({
        text: cause instanceof Error ? cause.message : "שליחת התשובה נכשלה",
        tone: "error",
      });
    } finally {
      setBusy(false);
    }
  }

  if (!question) {
    return (
      <main
        dir="rtl"
        className="app-background flex min-h-dvh items-center justify-center px-6 text-center"
      >
        <section className="surface-panel w-full max-w-md rounded-2xl p-8">
          {loading && (
            <div className="mx-auto h-9 w-9 animate-spin rounded-full border-4 border-violet-300/20 border-t-violet-300" />
          )}
          <p className="mt-4 font-bold text-slate-300">
            {loadError ?? "מכינים את לוח הסקר..."}
          </p>
          {loadError && (
            <div className="mt-5 flex justify-center gap-3">
              <button
                type="button"
                onClick={() => void loadQuestions()}
                className="primary-button px-5 py-2.5"
              >
                ניסיון נוסף
              </button>
              <button
                type="button"
                onClick={() => router.push("/")}
                className="secondary-button px-5 py-2.5"
              >
                חזרה ללובי
              </button>
            </div>
          )}
        </section>
      </main>
    );
  }

  const messageToneClass =
    roundMessage?.tone === "success"
      ? "border-emerald-400/25 bg-emerald-500/10 text-emerald-300"
      : roundMessage?.tone === "warning"
        ? "border-amber-400/25 bg-amber-500/10 text-amber-300"
        : "border-rose-400/25 bg-rose-500/10 text-rose-300";

  return (
    <main
      dir="rtl"
      className="app-background overflow-hidden p-2 sm:p-4"
      style={{ height: "var(--app-vh, 100dvh)" }}
    >
      <section className="surface-panel mx-auto flex h-full min-h-0 max-w-3xl flex-col overflow-hidden rounded-2xl">
        <header className="relative shrink-0 overflow-hidden border-b border-white/10 bg-violet-600/10 px-4 py-5 text-center sm:px-7 sm:py-6">
          <div className="pointer-events-none absolute inset-x-1/4 -top-24 h-44 rounded-full bg-violet-500/20 blur-3xl" />
          <button
            type="button"
            onClick={() => router.push("/")}
            className="absolute right-4 top-4 text-sm font-bold text-slate-400 transition hover:text-white"
          >
            חזרה ללובי <ArrowLeftIcon className="inline-block h-4 w-4 align-middle" />
          </button>
          <button
            type="button"
            onClick={chooseAnotherQuestion}
            disabled={busy || questions.length < 2}
            className="absolute left-4 top-4 text-sm font-bold text-violet-300 transition hover:text-white disabled:cursor-not-allowed disabled:opacity-40"
          >
            שאלה אחרת
          </button>

          <p className="relative mt-8 text-xs font-black tracking-[0.12em] text-amber-300 sm:mt-1">
            <AppIcon name="list" className="inline-block h-5 w-5 align-middle" /> שאלנו 100 אנשים
          </p>
          <h1 className="relative mx-auto mt-3 max-w-2xl text-xl font-black leading-snug text-white sm:text-3xl">
            {question.text}
          </h1>

          <div className="relative mx-auto mt-4 flex max-w-lg items-center justify-between gap-4 rounded-xl border border-white/10 bg-black/20 px-4 py-2.5">
            <div className="text-right">
              <span className="text-xs font-bold text-slate-400">ניקוד</span>
              <p className="text-xl font-black text-amber-300" dir="ltr">
                {score} / {question.max_points}
              </p>
            </div>
            <div className="text-left">
              <span className="text-xs font-bold text-slate-400">פסילות</span>
              <div
                className="mt-1 flex gap-1.5"
                dir="ltr"
                aria-label={`${strikes} פסילות מתוך ${STRIKE_LIMIT}`}
              >
                {Array.from({ length: STRIKE_LIMIT }, (_, index) => (
                  <span
                    key={index}
                    aria-hidden="true"
                    className={`flex h-7 w-7 items-center justify-center rounded-md border text-lg font-black transition ${
                      index < strikes
                        ? "border-rose-400/60 bg-rose-500/20 text-rose-300"
                        : "border-white/10 bg-white/[0.025] text-slate-600"
                    }`}
                  >
                    X
                  </span>
                ))}
              </div>
            </div>
          </div>
        </header>

        <div className="min-h-0 flex-1 overflow-y-auto p-3 sm:p-5">
          <ol
            className={`survey-board grid gap-2 sm:grid-cols-2 ${strikeFlash ? "survey-board--strike" : ""}`}
            aria-label="לוח התשובות"
          >
            {Array.from({ length: question.slot_count }, (_, index) => {
              const slot = revealedSlots[index];
              const isTopAnswer = index === 0;

              return (
                <li
                  key={index}
                  className={`survey-slot flex min-h-14 items-center gap-3 rounded-xl border p-2.5 ${
                    slot
                      ? isTopAnswer
                        ? "survey-slot--revealed border-amber-300/50 bg-amber-400/10"
                        : "survey-slot--revealed border-emerald-400/35 bg-emerald-500/10"
                      : isTopAnswer
                        ? "border-amber-300/30 bg-amber-400/[0.06]"
                        : "border-violet-400/20 bg-violet-950/35"
                  }`}
                  aria-label={
                    slot
                      ? `תשובה מספר ${index + 1}: ${slot.canonical}, ${slot.points} נקודות`
                      : `תשובה מספר ${index + 1} עדיין מוסתרת`
                  }
                >
                  <span
                    className={`flex h-9 w-9 shrink-0 items-center justify-center rounded-lg border text-lg font-black ${
                      isTopAnswer
                        ? "border-amber-300/35 bg-amber-400/15 text-amber-200"
                        : "border-violet-300/20 bg-violet-500/15 text-violet-200"
                    }`}
                  >
                    {index + 1}
                  </span>
                  {slot ? (
                    <>
                      <strong className="min-w-0 flex-1 text-right text-base text-white sm:text-lg">
                        {slot.canonical}
                      </strong>
                      <span className="shrink-0 rounded-full border border-amber-300/25 bg-amber-400/10 px-3 py-1 text-sm font-black text-amber-200">
                        {slot.points}
                      </span>
                    </>
                  ) : (
                    <span className="flex-1 text-center text-2xl font-black text-violet-200/50">
                      ?
                    </span>
                  )}
                </li>
              );
            })}
          </ol>

          {roundMessage && !roundEnded && (
            <p
              className={`mt-3 rounded-xl border p-2.5 text-center text-sm font-bold ${messageToneClass}`}
              aria-live="polite"
            >
              {roundMessage.text}
            </p>
          )}

          {roundEnded && (
            <section
              className={`mt-4 overflow-hidden rounded-2xl border p-5 text-center ${
                highScore
                  ? "border-amber-300/35 bg-gradient-to-br from-amber-400/15 via-violet-500/10 to-fuchsia-500/15"
                  : allRevealed
                    ? "border-emerald-400/25 bg-emerald-500/10"
                    : "border-rose-400/25 bg-rose-500/10"
              }`}
            >
              <div className="mx-auto flex h-14 w-14 items-center justify-center rounded-2xl border border-white/10 bg-black/20">
                <AppIcon
                  name={highScore ? "medal" : allRevealed ? "correct" : "incorrect"}
                  className="h-10 w-10"
                />
              </div>
              {highScore && (
                <p className="mt-3 text-sm font-black tracking-[0.16em] text-amber-300">
                  תשובה מנצחת!
                </p>
              )}
              <h2 className="mt-2 text-2xl font-black text-white">
                {allRevealed ? "פיצחתם את כל הלוח!" : "שלוש פסילות — הסיבוב נגמר"}
              </h2>
              <p className="mt-3 text-4xl font-black text-amber-300" dir="ltr">
                {score} / {question.max_points}
              </p>
              <p className="mt-1 text-sm text-slate-300">
                גיליתם {revealedIndices.length} מתוך {question.slot_count} תשובות
              </p>
              <div className="mt-5 grid grid-cols-2 gap-3">
                <button
                  type="button"
                  onClick={replayQuestion}
                  disabled={busy}
                  className="primary-button py-3 disabled:opacity-40"
                >
                  שוב
                </button>
                <button
                  type="button"
                  onClick={chooseAnotherQuestion}
                  disabled={busy || questions.length < 2}
                  className="secondary-button py-3 disabled:opacity-40"
                >
                  שאלה אחרת
                </button>
              </div>
            </section>
          )}
        </div>

        {!roundEnded && (
          <footer className="shrink-0 border-t border-white/10 bg-black/20 p-3 pb-[max(0.75rem,env(safe-area-inset-bottom))]">
            <form onSubmit={submitGuess} className="flex gap-2">
              <label htmlFor="survey-guess" className="sr-only">
                ניחוש תשובה
              </label>
              <input
                id="survey-guess"
                ref={inputRef}
                autoFocus
                value={draft}
                onChange={(event) => setDraft(event.target.value)}
                maxLength={80}
                autoComplete="off"
                placeholder="מה אנשים ענו?"
                className="dark-input min-w-0 flex-1 py-3"
              />
              <button
                type="submit"
                onPointerDown={(event) => event.preventDefault()}
                disabled={busy || !draft.trim()}
                className="primary-button px-6 disabled:opacity-40"
              >
                {busy ? "בודקים…" : "שליחה"}
              </button>
            </form>
          </footer>
        )}
      </section>

      <style jsx>{`
        .survey-slot {
          transform-origin: center;
          backface-visibility: hidden;
        }

        .survey-slot--revealed {
          animation: survey-flip 460ms cubic-bezier(0.2, 0.8, 0.2, 1);
        }

        .survey-board--strike {
          animation: survey-strike 500ms ease-in-out;
        }

        @keyframes survey-flip {
          0% {
            opacity: 0.2;
            transform: perspective(500px) rotateX(82deg) scale(0.96);
          }
          65% {
            transform: perspective(500px) rotateX(-7deg) scale(1.01);
          }
          100% {
            opacity: 1;
            transform: perspective(500px) rotateX(0) scale(1);
          }
        }

        @keyframes survey-strike {
          0%,
          100% {
            filter: none;
            transform: translateX(0);
          }
          18%,
          54% {
            filter: drop-shadow(0 0 14px rgba(251, 113, 133, 0.5));
            transform: translateX(-7px);
          }
          36%,
          72% {
            filter: drop-shadow(0 0 14px rgba(251, 113, 133, 0.5));
            transform: translateX(7px);
          }
        }

        @media (prefers-reduced-motion: reduce) {
          .survey-slot--revealed,
          .survey-board--strike {
            animation: none;
          }
        }
      `}</style>
    </main>
  );
}
