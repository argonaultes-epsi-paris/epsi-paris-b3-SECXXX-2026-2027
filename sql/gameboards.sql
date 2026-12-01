--
-- PostgreSQL database dump
--

\restrict 9INY6VWsrRY6TGXkJy8NRadKZvZ6pfvuG5mtSeoiDoVgIgkG3CMR03jkPkiB9AP

-- Dumped from database version 18.6 (Debian 18.6-1.pgdg13+2)
-- Dumped by pg_dump version 18.6 (Debian 18.6-1.pgdg13+2)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: gameboards; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.gameboards (
    id integer NOT NULL,
    title text,
    nb_players integer
);


ALTER TABLE public.gameboards OWNER TO postgres;

--
-- Name: gameboards_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.gameboards_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.gameboards_id_seq OWNER TO postgres;

--
-- Name: gameboards_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.gameboards_id_seq OWNED BY public.gameboards.id;


--
-- Name: gamers; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.gamers (
    id integer,
    username text,
    password text
);


ALTER TABLE public.gamers OWNER TO postgres;

--
-- Name: players; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.players (
    id integer NOT NULL,
    username text,
    password text
);


ALTER TABLE public.players OWNER TO postgres;

--
-- Name: players_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.players_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.players_id_seq OWNER TO postgres;

--
-- Name: players_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.players_id_seq OWNED BY public.players.id;


--
-- Name: gameboards id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.gameboards ALTER COLUMN id SET DEFAULT nextval('public.gameboards_id_seq'::regclass);


--
-- Name: players id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.players ALTER COLUMN id SET DEFAULT nextval('public.players_id_seq'::regclass);


--
-- Data for Name: gameboards; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.gameboards VALUES (1, 'pikit', 4);
INSERT INTO public.gameboards VALUES (2, 'uno', 8);
INSERT INTO public.gameboards VALUES (3, 'dominion', 2);


--
-- Data for Name: gamers; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.gamers VALUES (1, 'user1', 'pass1');
INSERT INTO public.gamers VALUES (2, 'user2', 'pass2');
INSERT INTO public.gamers VALUES (3, 'user3', 'pass3');
INSERT INTO public.gamers VALUES (4, 'user4', 'pass4');
INSERT INTO public.gamers VALUES (NULL, 'gamer1', 'pass1');


--
-- Data for Name: players; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.players VALUES (1, 'user1', 'pass1');
INSERT INTO public.players VALUES (2, 'user2', 'pass2');
INSERT INTO public.players VALUES (3, 'user3', 'pass3');
INSERT INTO public.players VALUES (4, 'user4', 'pass4');


--
-- Name: gameboards_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.gameboards_id_seq', 3, true);


--
-- Name: players_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.players_id_seq', 4, true);


--
-- PostgreSQL database dump complete
--

\unrestrict 9INY6VWsrRY6TGXkJy8NRadKZvZ6pfvuG5mtSeoiDoVgIgkG3CMR03jkPkiB9AP

