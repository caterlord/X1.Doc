import {useRef} from 'react';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import useBaseUrl from '@docusaurus/useBaseUrl';
import styles from './styles.module.css';

const labels = {
  en: ['Enlarge screenshot', 'Close'],
  'zh-TW': ['放大截圖', '關閉'],
  'zh-CN': ['放大截图', '关闭'],
};

type Props = {
  file: string;
  caption: string;
  width: number;
  height: number;
};

export default function PosScreen({file, caption, width, height}: Props) {
  const {i18n: {currentLocale}} = useDocusaurusContext();
  const language = ['zh-HK', 'zh-TW'].includes(currentLocale) ? 'zh-TW'
    : ['zh-CN', 'zh-SG'].includes(currentLocale) ? 'zh-CN' : 'en';
  const [expand, close] = labels[language];
  const src = useBaseUrl(`/img/manual/${language}/${file}`);
  const viewer = useRef<HTMLDialogElement>(null);

  return (
    <figure className={styles.figure}>
      <a href={src} aria-haspopup="dialog"
        onClick={event => {
          if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || !viewer.current?.showModal) return;
          event.preventDefault();
          viewer.current.showModal();
        }}>
        <img src={src} alt={caption} width={width} height={height} loading="lazy" decoding="async" />
        <span>{expand}</span>
      </a>
      <figcaption>{caption}</figcaption>
      <dialog ref={viewer} className={styles.viewer} aria-label={caption}
        onClick={event => {
          if (event.target === event.currentTarget) viewer.current?.close();
        }}>
        <button type="button" onClick={() => viewer.current?.close()}>{close} ×</button>
        <div tabIndex={0} role="region" aria-label={caption}>
          <img src={src} alt={caption} loading="lazy" />
        </div>
      </dialog>
    </figure>
  );
}
