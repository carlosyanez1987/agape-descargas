import { readFileSync } from "node:fs";
// packages/shared-utils/src/hymns.ts
/** Quita tildes, signos y mayúsculas para comparar textos. */
function normalize(text) {
	return text.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, " ").trim();
}
// packages/shared-utils/src/bible.ts
const chapterCounts = {
	GEN: ["Génesis", 50],
	EXO: ["Éxodo", 40],
	LEV: ["Levítico", 27],
	NUM: ["Números", 36],
	DEU: ["Deuteronomio", 34],
	JOS: ["Josué", 24],
	JDG: ["Jueces", 21],
	RUT: ["Rut", 4],
	"1SA": ["1 Samuel", 31],
	"2SA": ["2 Samuel", 24],
	"1KI": ["1 Reyes", 22],
	"2KI": ["2 Reyes", 25],
	"1CH": ["1 Crónicas", 29],
	"2CH": ["2 Crónicas", 36],
	EZR: ["Esdras", 10],
	NEH: ["Nehemías", 13],
	EST: ["Ester", 10],
	JOB: ["Job", 42],
	PSA: ["Salmos", 150],
	PRO: ["Proverbios", 31],
	ECC: ["Eclesiastés", 12],
	SNG: ["Cantares", 8],
	ISA: ["Isaías", 66],
	JER: ["Jeremías", 52],
	LAM: ["Lamentaciones", 5],
	EZK: ["Ezequiel", 48],
	DAN: ["Daniel", 12],
	HOS: ["Oseas", 14],
	JOL: ["Joel", 3],
	AMO: ["Amós", 9],
	OBA: ["Abdías", 1],
	JON: ["Jonás", 4],
	MIC: ["Miqueas", 7],
	NAM: ["Nahúm", 3],
	HAB: ["Habacuc", 3],
	ZEP: ["Sofonías", 3],
	HAG: ["Hageo", 2],
	ZEC: ["Zacarías", 14],
	MAL: ["Malaquías", 4],
	MAT: ["Mateo", 28],
	MRK: ["Marcos", 16],
	LUK: ["Lucas", 24],
	JHN: ["Juan", 21],
	ACT: ["Hechos", 28],
	ROM: ["Romanos", 16],
	"1CO": ["1 Corintios", 16],
	"2CO": ["2 Corintios", 13],
	GAL: ["Gálatas", 6],
	EPH: ["Efesios", 6],
	PHP: ["Filipenses", 4],
	COL: ["Colosenses", 4],
	"1TH": ["1 Tesalonicenses", 5],
	"2TH": ["2 Tesalonicenses", 3],
	"1TI": ["1 Timoteo", 6],
	"2TI": ["2 Timoteo", 4],
	TIT: ["Tito", 3],
	PHM: ["Filemón", 1],
	HEB: ["Hebreos", 13],
	JAS: ["Santiago", 5],
	"1PE": ["1 Pedro", 5],
	"2PE": ["2 Pedro", 3],
	"1JN": ["1 Juan", 5],
	"2JN": ["2 Juan", 1],
	"3JN": ["3 Juan", 1],
	JUD: ["Judas", 1],
	REV: ["Apocalipsis", 22]
};
/** Libros que solo traen algunas versiones. Van después de los 66 y el orden no se cambia: es la clave de los versículos. */
const extraCounts = {
	TOB: ["Tobías", 14],
	JDT: ["Judit", 16],
	ESG: ["Ester griego", 10],
	WIS: ["Sabiduría", 19],
	SIR: ["Eclesiástico", 51],
	BAR: ["Baruc", 6],
	LJE: ["Carta de Jeremías", 1],
	S3Y: ["Oración de Azarías", 1],
	SUS: ["Susana", 1],
	BEL: ["Bel y el Dragón", 1],
	"1MA": ["1 Macabeos", 16],
	"2MA": ["2 Macabeos", 15],
	"3MA": ["3 Macabeos", 7],
	"4MA": ["4 Macabeos", 18],
	"1ES": ["1 Esdras", 9],
	"2ES": ["2 Esdras", 16],
	MAN: ["Oración de Manasés", 1],
	PS2: ["Salmo 151", 1]
};
const counts = {
	...chapterCounts,
	...extraCounts
};
/** Todos los libros conocidos, en el orden que da la clave de cada versículo. Las claves de texto conservan su orden. */
const allBooks = [...Object.keys(chapterCounts), ...Object.keys(extraCounts)].map((key, i) => {
	const id = key;
	return {
		id,
		name: counts[id][0],
		chapters: counts[id][1],
		testament: i < 39 ? "antiguo" : i < 66 ? "nuevo" : "otros"
	};
});
allBooks.slice(0, 66);
new Map(allBooks.map((b) => [b.id, b]));
new Map(allBooks.map((b) => [b.id, normalize(b.name)]));
[
	"domingo",
	"lunes",
	"martes",
	"miércoles",
	"jueves",
	"viernes",
	"sábado"
].map((name) => name.charAt(0).toUpperCase() + name.slice(1));
[
	{
		id: "America/Argentina/Cordoba",
		name: "Argentina"
	},
	{
		id: "America/La_Paz",
		name: "Bolivia"
	},
	{
		id: "America/Sao_Paulo",
		name: "Brasil (San Pablo)"
	},
	{
		id: "America/Santiago",
		name: "Chile"
	},
	{
		id: "America/Bogota",
		name: "Colombia"
	},
	{
		id: "America/Costa_Rica",
		name: "Costa Rica"
	},
	{
		id: "America/Havana",
		name: "Cuba"
	},
	{
		id: "America/Guayaquil",
		name: "Ecuador"
	},
	{
		id: "America/El_Salvador",
		name: "El Salvador"
	},
	{
		id: "Europe/Madrid",
		name: "España"
	},
	{
		id: "America/New_York",
		name: "Estados Unidos, este (Nueva York, Miami)"
	},
	{
		id: "America/Chicago",
		name: "Estados Unidos, centro (Chicago, Houston)"
	},
	{
		id: "America/Denver",
		name: "Estados Unidos, montaña (Denver)"
	},
	{
		id: "America/Los_Angeles",
		name: "Estados Unidos, oeste (Los Ángeles)"
	},
	{
		id: "America/Guatemala",
		name: "Guatemala"
	},
	{
		id: "America/Tegucigalpa",
		name: "Honduras"
	},
	{
		id: "America/Mexico_City",
		name: "México (Ciudad de México)"
	},
	{
		id: "America/Managua",
		name: "Nicaragua"
	},
	{
		id: "America/Panama",
		name: "Panamá"
	},
	{
		id: "America/Asuncion",
		name: "Paraguay"
	},
	{
		id: "America/Lima",
		name: "Perú"
	},
	{
		id: "America/Puerto_Rico",
		name: "Puerto Rico"
	},
	{
		id: "America/Santo_Domingo",
		name: "República Dominicana"
	},
	{
		id: "America/Montevideo",
		name: "Uruguay"
	},
	{
		id: "America/Caracas",
		name: "Venezuela"
	}
][0].id;
// apps/mobile/src/modules/immersion/domain/immersion.ts
const WEEKDAYS = [
	"Domingo",
	"Lunes",
	"Martes",
	"Miércoles",
	"Jueves",
	"Viernes",
	"Sábado"
];
/** La web tiene títulos con "Miécoles" y "Miércules". */
const WEEKDAY = /\b(lunes|martes|mi[eé]r?c[ou]les|jueves|viernes|s[aá]bado|domingo)(?![a-záéíóú])/i;
const NAMED = {
	amp: "&",
	lt: "<",
	gt: ">",
	quot: "\"",
	apos: "'",
	nbsp: " "
};
/** Aviso repetido con un enlace a Instagram: no es parte de la lectura. */
const AD = /^¿Sabías que también tenemos la inmersión para niños/i;
/** Quita las etiquetas y deja el texto de la web sin cambios. */
function plainText(html) {
	return html.replace(/<[^>]*>/g, "").replace(/&(?:#(\d+)|#x([\da-f]+)|(\w+));/gi, (all, dec, hex, name) => name ? NAMED[name] ?? all : String.fromCodePoint(dec ? Number(dec) : parseInt(hex ?? "", 16))).replace(/\s+/g, " ").trim();
}
/** Separa los puntos. Los de una lista llevan el número que la web muestra delante. */
function readPoints(html) {
	const points = [];
	let next = null;
	const text = html.replace(/<br\s*\/?>\s*(?!\s*\d+\.\s*[^\s\d])/gi, " ");
	for (const piece of text.split(/(?=<(?:ol|ul|li|p|h\d|div|br)\b)|(?<=<\/(?:ol|ul|li|p|h\d|div)>)/i)) {
		const list = /^<ol\b[^>]*?(?:start="(\d+)")?[^>]*>/i.exec(piece);
		if (list) next = Number(/start="(\d+)"/i.exec(list[0])?.[1] ?? 1);
		const item = /^<li\b/i.test(piece);
		const line = plainText(piece);
		if (item && next !== null) {
			points.push(`${next}. ${line}`);
			next += 1;
		} else if (line && !AD.test(line)) points.push(line.replace(/^(\d+)\.(?=[^\s\d])/, "$1. "));
		if (/<\/ol>/i.test(piece)) next = null;
	}
	return points.filter((p) => !/^\d+\.\s*$/.test(p));
}
function readTitle(raw) {
	const text = plainText(raw);
	const found = WEEKDAY.exec(text)?.[1];
	const weekday = found ? WEEKDAYS.find((d) => normalize(d).slice(0, 3) === normalize(found).slice(0, 3)) ?? null : null;
	const rest = text.replace(WEEKDAY, "").replace(/\s+/g, " ");
	const numbered = /\b(?:mensaje|mens|m)\s*\.?\s*(\d+)\s*(?:\(\d+\))?\s*[.:–-]*\s*(.+)$/i.exec(rest);
	if (numbered) return {
		weekday,
		number: String(Number(numbered[1])),
		title: (numbered[2] ?? "").trim()
	};
	return {
		weekday,
		number: null,
		title: (rest.includes("|") ? rest.slice(rest.indexOf("|") + 1) : rest).trim()
	};
}
/** Convierte una publicación, o null si no está en español o no trae texto. */
function toDay(post) {
	if (/^\s*IMERS/i.test(plainText(post.title.rendered))) return null;
	const points = readPoints(post.content.rendered);
	if (points.length === 0) return null;
	return {
		id: post.id,
		date: post.date,
		modified: post.modified,
		...readTitle(post.title.rendered),
		points
	};
}
/** Las lecturas de `newer` reemplazan a las del mismo número en `base`. */
function mergeDays(base, newer) {
	const byId = new Map(base.map((d) => [d.id, d]));
	for (const day of newer) byId.set(day.id, day);
	return [...byId.values()].sort((a, b) => a.date.localeCompare(b.date) || a.id - b.id);
}
/** Agrega las traducciones de los días que todavía no tienen su lectura oficial en español. */
function withTranslations(official, translated) {
	const covered = (t) => official.some((d) => d.date.slice(0, 10) === t.date.slice(0, 10) || d.number !== null && d.number === t.number && d.weekday === t.weekday && Math.abs(time(d.date) - time(t.date)) < 45 * DAY);
	return mergeDays(official, translated.filter((t) => !covered(t)));
}
const time = (date) => Date.parse(`${date.slice(0, 10)}T00:00:00Z`);
const DAY = 864e5;
// scripts/audios-inmersion/lista.ts
/** Las últimas inmersiones, elegidas con las mismas reglas de la app. Uso: node lista.mjs inmersion-traducida.json límite */
const API = "https://oquetemosvistoeouvido.com.br/wp-json/wp/v2/posts?categories=134&_fields=id,date,modified,title,content";
const [, , file = "", limit = "100"] = process.argv;
const response = await fetch(`${API}&orderby=date&order=desc&per_page=100`);
if (!response.ok) throw new Error(`La web respondió ${response.status}`);
const official = (await response.json()).map(toDay).filter((d) => d !== null);
const translated = JSON.parse(readFileSync(file, "utf8"));
const days = withTranslations(mergeDays([], official), translated).slice(-Number(limit)).reverse();
console.log(JSON.stringify(days.map(({ id, date, points }) => ({
	id,
	date,
	points,
	chars: points.reduce((sum, p) => sum + p.length, 0)
}))));
export {};
