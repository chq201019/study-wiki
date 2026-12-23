---
title: "时序图与数据手册阅读：中断 / 复位 / PWM / 看门狗"
description: "时序图与数据手册阅读：中断 / 复位 / PWM / 看门狗：共 54 篇文档"
sidebar_label: "目录"
---

# 时序图与数据手册阅读：中断 / 复位 / PWM / 看门狗

> 本目录共 **54 篇**。

[← 上一目录：时钟树 / 定时器寄存器 / 中断向量 / 低功耗模式对照](../r04-rf06-analog-registers/index.md) ｜ [↑ 上级目录](../index.mdx) ｜ [下一目录：速查表入口与 GPIO/中断/定时器主题导航 →](../r04-rf-01-deepen/index.md)

## 目录

1. [PWM 死区与互补时序：选型与替代对照](./001-pwm-02-16-selection-alternate.md)
2. [PWM 死区与互补时序：仪器与测试点清单（清单）](./002-pwm-02-13-instrument-testpoints.md)
3. [ADC 采样与转换时序：PWM 频率/死区换算（低功耗）](./003-pwm-01-07-pwm-deadtime-calc.md)
4. [PWM 死区与互补时序：参考电压与增益换算（安全）](./004-pwm-02-05-vref-gain-calc.md)
5. [PWM 死区与互补时序：索引入口与导航结构（验收）](./005-pwm-02-01-index-nav.md)
6. [电机相电流采样窗口：PWM 频率/死区换算（低功耗）](./006-motor-04-07-pwm-deadtime-calc.md)
7. [电源上电与软启动时序：API 语义与移植对照（安全）](./007-power-03-11-api-porting-table.md)
8. [ADC 采样与转换时序：电池充电/保护阈值表（验收）](./008-battery-01-09-battery-threshold-table.md)
9. [电机相电流采样窗口：选型与替代对照（量产）](./009-motor-04-16-selection-alternate.md)
10. [电源上电与软启动时序：命令与工具参数（成本）](./010-power-03-19-command-tools.md)
11. [电源上电与软启动时序：引脚与模拟通道映射（排错）](./011-power-03-02-pin-map.md)
12. [电机相电流采样窗口：API 语义与移植对照（面试）](./012-motor-04-11-api-porting-table.md)
13. [PWM 死区与互补时序：电机驱动接线对照（热设计）](./013-motor-02-10-motor-wiring-table.md)
14. [电源上电与软启动时序：电源树与功耗预算（实战）](./014-power-03-08-power-tree-budget.md)
15. [PWM 死区与互补时序：引脚与模拟通道映射（复盘）](./015-pwm-02-02-pin-map.md)
16. [ADC 采样与转换时序：API 语义与移植对照（标定）](./016-adc-01-11-api-porting-table.md)
17. [电源上电与软启动时序：错误码与状态索引（进阶）](./017-power-03-04-error-status-index.md)
18. [PWM 死区与互补时序：资料版本与勘误（对照）](./018-pwm-02-15-version-errata.md)
19. [电源上电与软启动时序：索引入口与导航结构（边界与异常）](./019-power-03-01-index-nav.md)
20. [PWM 死区与互补时序：故障排查树](./020-pwm-02-14-fault-tree.md)
21. [PWM 死区与互补时序：组合检索与案例复盘（清单）](./021-pwm-02-20-search-case-review.md)
22. [ADC 采样与转换时序：引脚与模拟通道映射（边界与异常）](./022-adc-01-02-pin-map.md)
23. [ADC 采样与转换时序：跨型号兼容矩阵](./023-adc-01-12-compat-matrix.md)
24. [PWM 死区与互补时序：标定与验收判据（清单）](./024-pwm-02-18-cal-acceptance.md)
25. [ADC 采样与转换时序：资料版本与勘误（低功耗）](./025-adc-01-15-version-errata.md)
26. [电源上电与软启动时序：采样/转换时序（安全）](./026-power-03-06-sample-timing.md)
27. [电机相电流采样窗口：资料版本与勘误（验收）](./027-motor-04-15-version-errata.md)
28. [ADC 采样与转换时序：命令与工具参数（量产）](./028-adc-01-19-command-tools.md)
29. [电机相电流采样窗口：标定与验收判据（成本）](./029-motor-04-18-cal-acceptance.md)
30. [PWM 死区与互补时序：寄存器与位域总表（排错）](./030-pwm-02-03-reg-bitfield.md)
31. [电机相电流采样窗口：仪器与测试点清单（面试）](./031-motor-04-13-instrument-testpoints.md)
32. [电机相电流采样窗口：引脚与模拟通道映射（热设计）](./032-motor-04-02-pin-map.md)
33. [ADC 采样与转换时序：选型与替代对照（实战）](./033-adc-01-16-selection-alternate.md)
34. [电机相电流采样窗口：电池充电/保护阈值表（复盘）](./034-battery-04-09-battery-threshold-table.md)
35. [ADC 采样与转换时序：索引入口与导航结构（标定）](./035-adc-01-01-index-nav.md)
36. [电源上电与软启动时序：选型与替代对照（进阶）](./036-power-03-16-selection-alternate.md)
37. [电源上电与软启动时序：标定与验收判据（对照）](./037-power-03-18-cal-acceptance.md)
38. [ADC 采样与转换时序：电源树与功耗预算（标定）](./038-power-01-08-power-tree-budget.md)
39. [PWM 死区与互补时序：错误码与状态索引（进阶）](./039-pwm-02-04-error-status-index.md)
40. [ADC 采样与转换时序：标定与验收判据（对照）](./040-adc-01-18-cal-acceptance.md)
41. [电机相电流采样窗口：安全与保护边界（边界与异常）](./041-motor-04-17-safety-boundary.md)
42. [ADC 采样与转换时序：仪器与测试点清单](./042-adc-01-13-instrument-testpoints.md)
43. [电机相电流采样窗口：电机驱动接线对照（清单）](./043-motor-04-10-motor-wiring-table.md)
44. [电机相电流采样窗口：索引入口与导航结构（低功耗）](./044-motor-04-01-index-nav.md)
45. [PWM 死区与互补时序：命令与工具参数（安全）](./045-pwm-02-19-command-tools.md)
46. [PWM 死区与互补时序：API 语义与移植对照（验收）](./046-pwm-02-11-api-porting-table.md)
47. [电源上电与软启动时序：资料版本与勘误（量产）](./047-power-03-15-version-errata.md)
48. [PWM 死区与互补时序：跨型号兼容矩阵（成本）](./048-pwm-02-12-compat-matrix.md)
49. [ADC 采样与转换时序：组合检索与案例复盘（排错）](./049-adc-01-20-search-case-review.md)
50. [ADC 采样与转换时序：寄存器与位域总表（面试）](./050-adc-01-03-reg-bitfield.md)
51. [电源上电与软启动时序：电机驱动接线对照（热设计）](./051-motor-03-10-motor-wiring-table.md)
52. [电源上电与软启动时序：参考电压与增益换算（实战）](./052-power-03-05-vref-gain-calc.md)
53. [PWM 死区与互补时序：采样/转换时序（复盘）](./053-pwm-02-06-sample-timing.md)
54. [ADC 采样与转换时序：安全与保护边界（热设计）](./054-power-01-17-safety-boundary.md)
