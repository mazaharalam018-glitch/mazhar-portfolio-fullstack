import { motion } from 'framer-motion'
import SectionHeading from '../components/SectionHeading'
import { Braces, Layers3, Rocket, HeartHandshake } from 'lucide-react'
import { useSiteProfile } from '../components/useSiteProfile'

export default function About() {
  const profile = useSiteProfile()
  return <section id="about" className="section-wrap about-section">
    <SectionHeading eyebrow="A bit about me" title="Crafting clean code." accent="Building useful things."
      description="A developer and freelance partner focused on thoughtful interfaces and dependable backend systems."/>
    <div className="about-grid">
      <motion.div className="about-photo" whileHover={{rotateY:5,rotateX:-3}} transition={{type:'spring',stiffness:150}}>
        <img src={profile.about_image || profile.hero_image || 'https://images.unsplash.com/photo-1521737711867-e3b97375f902?auto=format&fit=crop&w=900&q=80'} alt="Mazhar Alam workspace"/>
        <span className="photo-tag">Curiosity → creativity → code</span>
      </motion.div>
      <div className="about-text">
        <h3>Developer by craft.<br/><span className="gradient-text">Freelancer by choice.</span></h3>
        <p>{profile.bio || "I'm Mazhar Alam, a Full Stack Developer working with React, Python, Django, Django REST Framework and PostgreSQL. I build responsive websites, business platforms and custom web applications."}</p>
        <p>I also work as a freelancer, helping clients turn ideas into professional digital products — from frontend design and API development to database integration and deployment.</p>
        <div className="about-facts">
          <div><b>01</b><span>Frontend<br/>Development</span></div>
          <div><b>02</b><span>Backend &<br/>API Engineering</span></div>
          <div><b>03</b><span>Freelance<br/>Web Solutions</span></div>
        </div>
      </div>
    </div>
    <div className="value-cards">{[[Braces,'Clean, maintainable code'],[Layers3,'Thoughtful UI/UX'],[Rocket,'Fast iteration'],[HeartHandshake,'Freelance & client support']].map(([Icon,t])=>
      <motion.div className="value-card" key={t} whileHover={{y:-5}}><span className="value-icon"><Icon/></span><span>{t}</span></motion.div>)}</div>
  </section>
}
