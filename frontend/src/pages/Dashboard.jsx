import React from 'react' 
import { Typography, Container, Paper, Grid } from '@mui/material' 
 
const Dashboard = () =
  return ( 
    <Container maxWidth="xl"> 
      <Paper elevation={3} style={{ padding: '20px', marginTop: '20px' }}> 
        <Typography variant="h4" gutterBottom> 
          Smart IV Fluid System Dashboard 
        </Typography> 
        <Typography variant="body1"> 
          Welcome to the Smart IV Fluid Monitoring System 
        </Typography> 
        <Grid container spacing={3} style={{ marginTop: '20px' }}> 
          <Grid item xs={12} md={4}> 
            <Paper style={{ padding: '20px', textAlign: 'center' }}> 
              <Typography variant="h6">Active Infusions</Typography> 
              <Typography variant="h3">0</Typography> 
            </Paper> 
          </Grid> 
          <Grid item xs={12} md={4}> 
            <Paper style={{ padding: '20px', textAlign: 'center' }}> 
              <Typography variant="h6">Alerts</Typography> 
              <Typography variant="h3" color="error">0</Typography> 
            </Paper> 
          </Grid> 
          <Grid item xs={12} md={4}> 
            <Paper style={{ padding: '20px', textAlign: 'center' }}> 
              <Typography variant="h6">Connected Devices</Typography> 
              <Typography variant="h3">0</Typography> 
            </Paper> 
          </Grid> 
        </Grid> 
      </Paper> 
    </Container> 
  ) 
} 
 
export default Dashboard 
