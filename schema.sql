-- View: project_bom_costs
-- Purpose: Automatically calculates cost variance between quoted and actual material usage.

CREATE OR REPLACE VIEW project_bom_costs AS
SELECT 
    pb.id AS bom_id,
    pb.project_id,
    m.name AS material_name,
    m.unit_cost,
    pb.quoted_qty,
    pb.actual_qty,
    -- The Math: Calculate Totals
    (pb.quoted_qty * m.unit_cost) AS total_quoted_cost,
    (pb.actual_qty * m.unit_cost) AS total_actual_cost,
    -- The Business Logic: Calculate Variance
    ((pb.quoted_qty * m.unit_cost) - (pb.actual_qty * m.unit_cost)) AS cost_variance
FROM 
    project_bom pb
JOIN 
    materials m ON pb.material_id = m.id;