"use client"

import { useState, useEffect, useRef } from "react"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Input } from "@/components/ui/input"
import { Badge } from "@/components/ui/badge"
import { ScrollArea } from "@/components/ui/scroll-area"
import { Progress } from "@/components/ui/progress"
import { Spinner } from "@/components/ui/spinner"
import {
  Accordion,
  AccordionContent,
  AccordionItem,
  AccordionTrigger,
} from "@/components/ui/accordion"
import {
  Search,
  X,
  Activity,
  MessageCircle,
  Send,
  Stethoscope,
  AlertCircle,
  ChevronRight,
  Heart,
  Shield,
  Brain,
} from "lucide-react"

interface Prediction {
  disease: string
  confidence: number
  description: string
  precautions: string[]
}

interface ChatMessage {
  role: "user" | "assistant"
  content: string
}

export default function HealthAssistant() {
  const [symptoms, setSymptoms] = useState<string[]>([])
  const [availableSymptoms, setAvailableSymptoms] = useState<string[]>([])
  const [searchQuery, setSearchQuery] = useState("")
  const [predictions, setPredictions] = useState<Prediction[]>([])
  const [isLoading, setIsLoading] = useState(false)
  const [showChat, setShowChat] = useState(false)
  const [chatMessages, setChatMessages] = useState<ChatMessage[]>([])
  const [chatInput, setChatInput] = useState("")
  const [isChatLoading, setIsChatLoading] = useState(false)
  const chatEndRef = useRef<HTMLDivElement>(null)

  // Fetch available symptoms on mount
  useEffect(() => {
    fetch("/api/symptoms")
      .then((res) => res.json())
      .then((data) => setAvailableSymptoms(data.symptoms || []))
      .catch(console.error)
  }, [])

  // Auto-scroll chat
  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: "smooth" })
  }, [chatMessages])

  const filteredSymptoms = availableSymptoms.filter(
    (symptom) =>
      symptom.toLowerCase().includes(searchQuery.toLowerCase()) &&
      !symptoms.includes(symptom)
  )

  const addSymptom = (symptom: string) => {
    if (!symptoms.includes(symptom)) {
      setSymptoms([...symptoms, symptom])
    }
    setSearchQuery("")
  }

  const removeSymptom = (symptom: string) => {
    setSymptoms(symptoms.filter((s) => s !== symptom))
  }

  const getPredictions = async () => {
    if (symptoms.length === 0) return

    setIsLoading(true)
    try {
      const res = await fetch("/api/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ symptoms }),
      })
      const data = await res.json()
      setPredictions(data.predictions || [])
    } catch (error) {
      console.error("Prediction error:", error)
    }
    setIsLoading(false)
  }

  const sendChatMessage = async () => {
    if (!chatInput.trim()) return

    const userMessage = chatInput.trim()
    setChatMessages((prev) => [...prev, { role: "user", content: userMessage }])
    setChatInput("")
    setIsChatLoading(true)

    try {
      const res = await fetch("/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: userMessage }),
      })
      const data = await res.json()
      setChatMessages((prev) => [
        ...prev,
        { role: "assistant", content: data.response },
      ])
    } catch (error) {
      console.error("Chat error:", error)
      setChatMessages((prev) => [
        ...prev,
        { role: "assistant", content: "Sorry, I couldn't process your request." },
      ])
    }
    setIsChatLoading(false)
  }

  const getConfidenceColor = (confidence: number) => {
    if (confidence >= 70) return "bg-chart-1"
    if (confidence >= 50) return "bg-chart-2"
    return "bg-chart-3"
  }

  return (
    <main className="min-h-screen bg-background">
      {/* Header */}
      <header className="border-b border-border bg-card/80 backdrop-blur-sm sticky top-0 z-50">
        <div className="max-w-5xl mx-auto px-4 py-4 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="p-2 rounded-xl bg-primary/10">
              <Activity className="h-6 w-6 text-primary" />
            </div>
            <div>
              <h1 className="text-xl font-semibold text-foreground">AI Health Assistant</h1>
              <p className="text-sm text-muted-foreground">Symptom Analysis</p>
            </div>
          </div>
          <Button
            variant={showChat ? "default" : "outline"}
            size="sm"
            onClick={() => setShowChat(!showChat)}
            className="gap-2"
          >
            <MessageCircle className="h-4 w-4" />
            <span className="hidden sm:inline">Health Chat</span>
          </Button>
        </div>
      </header>

      <div className="max-w-5xl mx-auto px-4 py-8">
        <div className="grid lg:grid-cols-2 gap-8">
          {/* Left Column - Symptom Input */}
          <div className="space-y-6">
            {/* Symptom Search */}
            <Card className="border-border shadow-sm">
              <CardHeader className="pb-3">
                <CardTitle className="text-lg flex items-center gap-2">
                  <Stethoscope className="h-5 w-5 text-primary" />
                  Enter Your Symptoms
                </CardTitle>
              </CardHeader>
              <CardContent className="space-y-4">
                <div className="relative">
                  <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-muted-foreground" />
                  <Input
                    placeholder="Search symptoms..."
                    value={searchQuery}
                    onChange={(e) => setSearchQuery(e.target.value)}
                    className="pl-10"
                  />
                </div>

                {/* Symptom Suggestions */}
                {searchQuery && filteredSymptoms.length > 0 && (
                  <ScrollArea className="h-40 rounded-lg border border-border bg-card">
                    <div className="p-2 space-y-1">
                      {filteredSymptoms.slice(0, 10).map((symptom) => (
                        <button
                          key={symptom}
                          onClick={() => addSymptom(symptom)}
                          className="w-full text-left px-3 py-2 rounded-md text-sm hover:bg-secondary transition-colors flex items-center justify-between group"
                        >
                          <span className="capitalize">{symptom}</span>
                          <ChevronRight className="h-4 w-4 text-muted-foreground opacity-0 group-hover:opacity-100 transition-opacity" />
                        </button>
                      ))}
                    </div>
                  </ScrollArea>
                )}

                {/* Selected Symptoms */}
                {symptoms.length > 0 && (
                  <div className="space-y-3">
                    <p className="text-sm font-medium text-muted-foreground">
                      Selected symptoms ({symptoms.length})
                    </p>
                    <div className="flex flex-wrap gap-2">
                      {symptoms.map((symptom) => (
                        <Badge
                          key={symptom}
                          variant="secondary"
                          className="gap-1 pr-1 capitalize"
                        >
                          {symptom}
                          <button
                            onClick={() => removeSymptom(symptom)}
                            className="ml-1 p-0.5 rounded-full hover:bg-muted-foreground/20 transition-colors"
                          >
                            <X className="h-3 w-3" />
                          </button>
                        </Badge>
                      ))}
                    </div>
                  </div>
                )}

                {/* Analyze Button */}
                <Button
                  onClick={getPredictions}
                  disabled={symptoms.length === 0 || isLoading}
                  className="w-full gap-2"
                >
                  {isLoading ? (
                    <>
                      <Spinner className="h-4 w-4" />
                      Analyzing...
                    </>
                  ) : (
                    <>
                      <Brain className="h-4 w-4" />
                      Analyze Symptoms
                    </>
                  )}
                </Button>
              </CardContent>
            </Card>

            {/* Quick Tips */}
            <Card className="border-border bg-secondary/30">
              <CardContent className="py-4">
                <div className="flex gap-3">
                  <AlertCircle className="h-5 w-5 text-primary shrink-0 mt-0.5" />
                  <div className="space-y-1">
                    <p className="text-sm font-medium text-foreground">Important Note</p>
                    <p className="text-sm text-muted-foreground leading-relaxed">
                      This tool provides general health information only. Always consult a healthcare professional for accurate diagnosis and treatment.
                    </p>
                  </div>
                </div>
              </CardContent>
            </Card>
          </div>

          {/* Right Column - Results or Chat */}
          <div className="space-y-6">
            {showChat ? (
              /* Chat Interface */
              <Card className="border-border shadow-sm h-[500px] flex flex-col">
                <CardHeader className="pb-3 border-b border-border">
                  <CardTitle className="text-lg flex items-center gap-2">
                    <MessageCircle className="h-5 w-5 text-primary" />
                    Health Assistant Chat
                  </CardTitle>
                </CardHeader>
                <ScrollArea className="flex-1 p-4">
                  <div className="space-y-4">
                    {chatMessages.length === 0 && (
                      <div className="text-center py-8 space-y-3">
                        <div className="p-3 rounded-full bg-primary/10 w-fit mx-auto">
                          <Heart className="h-6 w-6 text-primary" />
                        </div>
                        <p className="text-muted-foreground text-sm">
                          Ask me anything about health and wellness
                        </p>
                      </div>
                    )}
                    {chatMessages.map((msg, i) => (
                      <div
                        key={i}
                        className={`flex ${
                          msg.role === "user" ? "justify-end" : "justify-start"
                        } animate-fade-in`}
                      >
                        <div
                          className={`max-w-[85%] rounded-2xl px-4 py-2.5 ${
                            msg.role === "user"
                              ? "bg-primary text-primary-foreground"
                              : "bg-secondary text-secondary-foreground"
                          }`}
                        >
                          <p className="text-sm leading-relaxed">{msg.content}</p>
                        </div>
                      </div>
                    ))}
                    {isChatLoading && (
                      <div className="flex justify-start animate-fade-in">
                        <div className="bg-secondary rounded-2xl px-4 py-3">
                          <div className="flex gap-1">
                            <span className="w-2 h-2 bg-muted-foreground/50 rounded-full animate-pulse-soft" />
                            <span className="w-2 h-2 bg-muted-foreground/50 rounded-full animate-pulse-soft [animation-delay:150ms]" />
                            <span className="w-2 h-2 bg-muted-foreground/50 rounded-full animate-pulse-soft [animation-delay:300ms]" />
                          </div>
                        </div>
                      </div>
                    )}
                    <div ref={chatEndRef} />
                  </div>
                </ScrollArea>
                <div className="p-4 border-t border-border">
                  <form
                    onSubmit={(e) => {
                      e.preventDefault()
                      sendChatMessage()
                    }}
                    className="flex gap-2"
                  >
                    <Input
                      placeholder="Type your health question..."
                      value={chatInput}
                      onChange={(e) => setChatInput(e.target.value)}
                      disabled={isChatLoading}
                    />
                    <Button
                      type="submit"
                      size="icon"
                      disabled={!chatInput.trim() || isChatLoading}
                    >
                      <Send className="h-4 w-4" />
                    </Button>
                  </form>
                </div>
              </Card>
            ) : (
              /* Prediction Results */
              <Card className="border-border shadow-sm">
                <CardHeader className="pb-3">
                  <CardTitle className="text-lg flex items-center gap-2">
                    <Shield className="h-5 w-5 text-primary" />
                    Analysis Results
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  {predictions.length === 0 ? (
                    <div className="text-center py-12 space-y-3">
                      <div className="p-4 rounded-full bg-secondary w-fit mx-auto">
                        <Activity className="h-8 w-8 text-muted-foreground" />
                      </div>
                      <div className="space-y-1">
                        <p className="font-medium text-foreground">No analysis yet</p>
                        <p className="text-sm text-muted-foreground">
                          Enter your symptoms to get predictions
                        </p>
                      </div>
                    </div>
                  ) : (
                    <Accordion type="single" collapsible className="space-y-3">
                      {predictions.map((pred, i) => (
                        <AccordionItem
                          key={i}
                          value={`item-${i}`}
                          className="border border-border rounded-lg px-4 data-[state=open]:bg-secondary/30 transition-colors"
                        >
                          <AccordionTrigger className="hover:no-underline py-4">
                            <div className="flex items-center gap-4 w-full pr-4">
                              <div className="flex-1 text-left">
                                <p className="font-medium text-foreground">
                                  {pred.disease}
                                </p>
                                <div className="flex items-center gap-2 mt-1">
                                  <Progress
                                    value={pred.confidence}
                                    className={`h-2 w-24 ${getConfidenceColor(pred.confidence)}`}
                                  />
                                  <span className="text-xs text-muted-foreground">
                                    {pred.confidence.toFixed(1)}%
                                  </span>
                                </div>
                              </div>
                            </div>
                          </AccordionTrigger>
                          <AccordionContent className="pb-4 pt-0">
                            <div className="space-y-4">
                              <div>
                                <p className="text-xs font-medium text-muted-foreground uppercase tracking-wide mb-1">
                                  Description
                                </p>
                                <p className="text-sm text-foreground leading-relaxed">
                                  {pred.description}
                                </p>
                              </div>
                              <div>
                                <p className="text-xs font-medium text-muted-foreground uppercase tracking-wide mb-2">
                                  Recommended Precautions
                                </p>
                                <ul className="space-y-1.5">
                                  {pred.precautions.map((prec, j) => (
                                    <li
                                      key={j}
                                      className="flex items-start gap-2 text-sm text-foreground"
                                    >
                                      <span className="w-1.5 h-1.5 rounded-full bg-primary mt-2 shrink-0" />
                                      {prec}
                                    </li>
                                  ))}
                                </ul>
                              </div>
                            </div>
                          </AccordionContent>
                        </AccordionItem>
                      ))}
                    </Accordion>
                  )}
                </CardContent>
              </Card>
            )}
          </div>
        </div>
      </div>
    </main>
  )
}
