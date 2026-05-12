import type { CountryType } from './types/CountryType'

export default function Country({ country }: { country: CountryType }) {
    return (
        <div className="country" key={country.ccn3}>
            <h1>{country.name.common}</h1>
            <img src={country.flags.png} alt={country.flags.alt} />
        </div>
    )
}