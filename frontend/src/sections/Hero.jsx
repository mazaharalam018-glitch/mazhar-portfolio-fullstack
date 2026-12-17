import { motion } from 'framer-motion'
import { ArrowRight, Play, Code2, Sparkles, Github, Linkedin, Instagram } from 'lucide-react'
import { useSiteProfile } from '../components/useSiteProfile'

export default function Hero() {
  const profile = useSiteProfile()
  const scrollTo = id => document.getElementById(id)?.scrollIntoView({ behavior: 'smooth' })
  return <section id="home" className="hero section-wrap">
    <div className="hero-copy">
      <motion.div className="availability" initial={{opacity:0,x:-20}} animate={{opacity:1,x:0}}>
        <span className="pulse-dot"/> Available for freelance projects & opportunities <Sparkles size={14}/>
      </motion.div>
      <motion.h1 initial={{opacity:0,y:25}} animate={{opacity:1,y:0}} transition={{delay:.12}}>
        Hi, I'm<br/><span className="gradient-text underline-accent">{profile.name || 'Mazhar Alam'}</span>
      </motion.h1>
      <motion.h2 initial={{opacity:0}} animate={{opacity:1}} transition={{delay:.25}}>{profile.role || 'Full Stack Developer & Freelancer'}</motion.h2>
      <motion.p className="hero-desc" initial={{opacity:0,y:16}} animate={{opacity:1,y:0}} transition={{delay:.32}}>
        {profile.headline || 'I build polished websites, web applications and reliable backend systems for businesses, founders and growing brands.'}
      </motion.p>
      <motion.div className="hero-actions" initial={{opacity:0}} animate={{opacity:1}} transition={{delay:.42}}>
        <button className="primary-btn" onClick={()=>scrollTo('projects')}>Explore Projects <ArrowRight size={17}/></button>
        <a className="play-link" href="#contact" onClick={e=>{e.preventDefault();scrollTo('contact')}}><span className="play-icon"><Play size={15} fill="currentColor"/></span> Hire me for freelance</a>
      </motion.div>
      <div className="hero-tech"><span>React</span><span>Python</span><span>Django</span><span>PostgreSQL</span><span>Tailwind CSS</span></div>
    </div>
    <motion.div className="hero-visual" initial={{opacity:0,scale:.94}} animate={{opacity:1,scale:1}} transition={{duration:.8,delay:.18}}>
      <div className="portrait-back back-purple"/><div className="portrait-back back-orange"/>
      <div className="portrait-frame">
        <img src={profile.hero_image || 'https://images.unsplash.com/photo-1521737711867-e3b97375f902?auto=format&fit=crop&w=900&q=85'} alt="Mazhar Alam — Full Stack Developer"/>
        <div className="portrait-overlay"/>
      </div>
      <div className="floating-code"><Code2/><span>Building ideas<br/><b>into reality</b></span></div>
      <div className="floating-stat"><span className="stat-icon">✦</span><div><strong>Freelance</strong><small>Web development</small></div></div>
      <div className="social-float">
        <a href="https://github.com/mazaharalam018-glitch" target="_blank" rel="noreferrer" aria-label="GitHub"><Github/></a>
        <a href="https://www.linkedin.com/in/mazhar-alam-916bb2342" target="_blank" rel="noreferrer" aria-label="LinkedIn"><Linkedin/></a>
        <a href="https://instagram.com/mazhar78609" target="_blank" rel="noreferrer" aria-label="Instagram"><Instagram/></a>
      </div>
      <div className="orb orb-one"/><div className="orb orb-two"/>
    </motion.div>
  </section>
}
