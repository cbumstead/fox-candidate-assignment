import Country from './Country'
import type { CountryType } from './types/CountryType'

export default function Countries({ countries }: { countries: CountryType[] }) {
    return (
        <>
            <h1>Countries</h1>
            {countries.map((country: CountryType) => (
                <Country country={country} />
            ))}
        </>
    )
}