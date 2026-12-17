import { useState } from 'react'
import { motion } from 'framer-motion'
import SectionHeading from '../components/SectionHeading'
import { Mail, MapPin, ArrowUpRight, Send, Github, Linkedin, Instagram, CheckCircle2, AlertCircle } from 'lucide-react'
import { useSiteProfile } from '../components/useSiteProfile'

const api = import.meta.env.VITE_API_BASE || 'http://127.0.0.1:8000/api'
const emptyForm = { name: '', email: '', subject: '', message: '' }

export default function Contact() {
  const [form, setForm] = useState(emptyForm)
  const [status, setStatus] = useState({ type: '', message: '' })
  const [sending, setSending] = useState(false)
  const profile = useSiteProfile()
  const update = event => setForm(current => ({ ...current, [event.target.name]: event.target.value }))

  async function submit(event) {
    event.preventDefault()
    if (sending) return
    setSending(true)
    setStatus({ type: 'loading', message: 'Sending your message…' })
    try {
      const response = await fetch(`${api}/contact/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify(form)
      })
      const data = await response.json().catch(() => ({}))
      if (!response.ok) {
        const firstError = Object.values(data)[0]
        throw new Error(Array.isArray(firstError) ? firstError[0] : 'Please check your details and try again.')
      }
      setForm(emptyForm)
      setStatus({ type: 'success', message: 'Message sent successfully! I’ll get back to you soon.' })
    } catch (error) {
      setStatus({ type: 'error', message: error.message || 'Unable to send right now. Please try again in a moment.' })
    } finally {
      setSending(false)
    }
  }

  return <section id="contact" className="section-wrap contact-section">
    <SectionHeading eyebrow="Let's connect" title="Have a project?" accent="Let's talk."
      description="Need a website, web application or a reliable development partner? Share your idea and let's discuss it."/>
    <div className="contact-grid">
      <motion.div className="contact-panel" initial={{opacity:0,x:-20}} whileInView={{opacity:1,x:0}} viewport={{once:true}}>
        <span className="contact-kicker">FREELANCE • COLLABORATION • DEVELOPMENT</span>
        <h3>Let's build something<br/><span className="gradient-text">worth sharing.</span></h3>
        <p>I'm available for freelance projects, business websites, custom web applications and ongoing development support.</p>
        {profile.email && <a className="contact-detail" href={`mailto:${profile.email}`}><span><Mail/></span><div><small>Email me</small><b>{profile.email}</b></div><ArrowUpRight/></a>}
        <div className="contact-detail"><span><MapPin/></span><div><small>Based in</small><b>{profile.location || 'Lucknow, India · Remote friendly'}</b></div></div>
        <div className="contact-socials">
          <a href="https://github.com/mazaharalam018-glitch" target="_blank" rel="noreferrer" aria-label="GitHub"><Github/></a>
          <a href="https://www.linkedin.com/in/mazhar-alam-916bb2342" target="_blank" rel="noreferrer" aria-label="LinkedIn"><Linkedin/></a>
          <a href="https://instagram.com/mazhar78609" target="_blank" rel="noreferrer" aria-label="Instagram"><Instagram/></a>
        </div>
        <div className="contact-decoration">MA<span>✦</span></div>
      </motion.div>
      <motion.form className="contact-form" onSubmit={submit} initial={{opacity:0,x:20}} whileInView={{opacity:1,x:0}} viewport={{once:true}}>
        <div className="form-row">
          <label>Your name<input name="name" placeholder="Enter your name" value={form.name} onChange={update} minLength="2" maxLength="120" required/></label>
          <label>Email address<input type="email" name="email" placeholder="you@example.com" value={form.email} onChange={update} required/></label>
        </div>
        <label>Subject<input name="subject" placeholder="Website, web app, collaboration…" value={form.subject} onChange={update} maxLength="180"/></label>
        <label>Your message<textarea name="message" rows="5" minLength="10" placeholder="Tell me about your project, goals and timeline…" value={form.message} onChange={update} required/></label>
        <button className="primary-btn" type="submit" disabled={sending}>{sending ? 'Sending…' : 'Send Message'} <Send size={16}/></button>
         {status.message && (
  <p className={"form-status " + status.type}
     role="status"
     aria-live="polite">
    {status.type === 'success' && <CheckCircle2 size={17} />}
    {status.type === 'error' && <AlertCircle size={17} />}
    {status.message}
  </p>
)}
        
      </motion.form>
    </div>
  </section>
}
