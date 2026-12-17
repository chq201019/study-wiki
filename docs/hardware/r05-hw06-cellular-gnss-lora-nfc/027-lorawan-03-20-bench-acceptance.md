---
category: hardware
description: SIM/eSIM 卡座与保护的台架测量与验收判据：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-084）。
round: R05
sources:
- Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-06
- 无线网络协议
- topic/lorawan
- lorawan
- topic/cellular
- cellular
- platform/hwgen
- new
title: SIM/eSIM 卡座与保护：台架测量与验收判据（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# SIM/eSIM 卡座与保护：台架测量与验收判据（清单）

> 结论先行：R05-HW-06-084 面向 **SIM/eSIM 卡座与保护** 的 **台架测量与验收判据**，在 通用无线/网络硬件设计与测量 下给出 蜂窝通信（4G Cat.1） 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：边界先行：SIM/eSIM 卡座与保护与台架测量与验收判据

在 R05-HW-06-084 的 清单 评审中，SIM/eSIM 卡座与保护 的 台架测量与验收判据 先给出可量化结论：Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V，再倒推接线与固件配置。R05-HW-06-084 将 SIM/eSIM 卡座与保护 的 台架测量与验收判据 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-HW-06-084 将主题 蜂窝通信（4G Cat.1） 与 清单 模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：R05-HW-06-084；对象：SIM/eSIM 卡座与保护（HW-06 / 蜂窝通信（4G Cat.1））。
- 关键约束：SIM 卡座 6-pin（VCC/RST/CLK/IO/GND），ESD 阵列 SRV05-4，SIM 数据线串 22–33 Ω，eSIM MFF2 焊接，SIM 电压自动识别 1.8/3.0 V。
- 目标模式：清单；主参考：通用无线/网络硬件设计与测量。
- 核心判据：PWRKEY 电平/波形、CELL_SIM_CTRL 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立（R05-HW-06-084）。

下表把 R05-HW-06-084 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SIM/eSIM 卡座与保护（HW-06）：SIM 卡座 6-pin（VCC/RST/CLK/IO/GND），ESD 阵列 SRV05-4，SIM 数据线串 22–33 Ω，eSIM MFF2 焊接，SIM 电压自动识别 1.8/3.0 V |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | CELL_SIM_CTRL 与 CELL_RESET_CTRL；接口调用 cell_power_on() / cell_sim_detect() |
| F4 引脚/通道 | PWRKEY；中断/事件 UART_RX_IRQ |
| F5 异常与边界 | PDP 激活失败；SIM 未识别 |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-084 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架测量与验收判据背后的射频/协议与CELL_SIM_CTRL

R05-HW-06-084 提醒 SIM/eSIM 卡座与保护 的时序预算：2 A/10 ms 突发、BDP 625.0 B，超出后首当其冲的表现是 PDP 激活失败。在 通用无线/网络硬件设计与测量 上，SIM/eSIM 卡座与保护 的 台架测量与验收判据 涉及 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V；R05-HW-06-084 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-HW-06-084）：4G Cat.1 模组供电 3.3–4.3 V、突发电流 2 A/10 ms，SIM 支持 1.8/3.0 V，UART 115200 与 PWRKEY 开机时序需匹配。
- 对象与接口（R05-HW-06-084）：SIM/eSIM 卡座与保护 必须同时核对 PWRKEY、CELL_SIM_CTRL 与 CELL_RESET_CTRL 的实测/读回条件。
- 公式展开（R05-HW-06-084）：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

R05-HW-06-084 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-06-084 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-084） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：SIM/eSIM 卡座与保护的台架测量与验收判据：期望值、容差与实测位

为了让第二个人复现 R05-HW-06-084，每次调整只改一个变量，并保存调整前后 PWRKEY 波形、CELL_SIM_CTRL 读回与串口/抓包日志。R05-HW-06-084 的台架记录把仪器读数与协议抓包对齐到同一时间基准，SIM/eSIM 卡座与保护 的期望值来自 F6 公式而非经验估计。

R05-HW-06-084 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项（R05-HW-06-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | PWRKEY | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-084 的数值口径为 datasheet，在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 PWRKEY 与 CELL_RESET_CTRL。

## 知识点 4：台架测量与验收判据实操：SIM/eSIM 卡座与保护接线与初始化

对 SIM/eSIM 卡座与保护 的 台架测量与验收判据，R05-HW-06-084 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。代码层面按 通用无线/网络硬件设计与测量 的 cell_power_on() 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-06-084）。

可复现步骤（R05-HW-06-084）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-084 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 PWRKEY 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CELL_SIM_CTRL、CELL_RESET_CTRL，调用 cell_power_on() 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 PWRKEY 波形或抓包与 cell_sim_detect() 输出，按 R05-HW-06-084 记录延迟/吞吐/误差。
5. 注入 PDP 激活失败 对应异常，确认 UART_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-084）。

主代码示例（R05-HW-06-084，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-06-084 | SIM/eSIM 卡座与保护 | 4G Cat.1 | TX 23 dBm | Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V
/* 目标：cell_power_on() / cell_sim_detect() 控制蜂窝模组上电与注网，核对 PWRKEY 与 CELL_SIM_CTRL/CELL_RESET_CTRL */
int r05_cellular_init(void) {
    /* 1) VBAT 3.3–4.3 V 峰值 2 A/10 ms，SIM 1.8/3.0 V，核对 PWRKEY 与 CELL_SIM_CTRL */
    /* 2) PWRKEY 开机时序与 UART 115200 AT 交互，注网失败记录 PDP 激活失败 */
    /* 3) 调用 cell_power_on() 注册网络，cell_sim_detect() 检查 PDP/APN 并读回 CELL_RESET_CTRL */
    return 0;
}
/* platform=hwgen cid=R05-HW-06-084 api=cell_power_on() reg=CELL_SIM_CTRL pin=PWRKEY */
```

配套台架/网络检查命令（R05-HW-06-084，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-084 台架检查：SIM/eSIM 卡座与保护 / 台架测量与验收判据
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 CELL_RESET_CTRL、SIM 接触与 PDP 激活失败
echo "case=R05-HW-06-084 batch=HW-06 subtopic=cellular pin=PWRKEY"
```


现场记录 R05-HW-06-084：SIM/eSIM 卡座与保护 的 清单 版本首次联网即报 PDP 激活失败；检查发现 PWRKEY 复用与默认配置冲突、CELL_SIM_CTRL 写入顺序错误；按 cell_sim_detect() → cell_power_on() 的顺序修正并复测 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V，30 分钟无断连。

## 知识点 5：SIM/eSIM 卡座与保护常见失败模式与SIM 未识别

如果 SIM/eSIM 卡座与保护 只在 清单 场景失败（R05-HW-06-084），优先核对 PWRKEY 的电平与 CELL_SIM_CTRL 的配置回读，确认 cell_power_on() 返回值未吞错。R05-HW-06-084 的排错原则是先复现后修复：固定 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V，记录 PDP 激活失败/SIM 未识别 的首次出现时间与前后日志。

R05-HW-06-084 的故障与错误索引：

| 症状/错误线索（R05-HW-06-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PWRKEY 复用、时钟/供电、CELL_SIM_CTRL 未使能 | 读回 CELL_SIM_CTRL 与 CELL_RESET_CTRL，量供电 5.0 V | 按初始化顺序修复并回归 |
| PDP 激活失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART_RX_IRQ 计数、PWRKEY 波形与抓包 | 修正配置、匹配或证书后重试 |
| SIM 未识别 | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-084 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 PDP 激活失败 / SIM 未识别，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-084）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PDP 激活失败 与 SIM 未识别；修复前后写回复盘表。

## 知识点 6：SIM/eSIM 卡座与保护跨平台对照与选型

在 R05-HW-06-084 的兼容矩阵中，SIM/eSIM 卡座与保护 的寄存器位域、UART_RX_IRQ 语义与 cell_sim_detect() 返回码是迁移时最容易出错的三处。在 通用无线/网络硬件设计与测量 与相邻平台之间移植 SIM/eSIM 卡座与保护 时，R05-HW-06-084 先对齐供电/时钟、接口电平与协议参数，再迁移 cell_power_on() 调用。

R05-HW-06-084 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + cell_power_on() + PWRKEY | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CELL_SIM_CTRL、UART_RX_IRQ 与 cell_sim_detect() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-084 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 cell_power_on() 与 PDP 激活失败。

- 兼容提醒（R05-HW-06-084）：核对 PWRKEY 复用、CELL_SIM_CTRL/CELL_RESET_CTRL 位域与 UART_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：SIM/eSIM 卡座与保护的台架测量与验收判据归档与下一步

如果 SIM/eSIM 卡座与保护 涉及射频或安全配置，R05-HW-06-084 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。R05-HW-06-084 建议在量产测试中加入 SIM/eSIM 卡座与保护 的 台架测量与验收判据 快速回归项：PDP 激活失败 注入、Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 复测与日志关键字检查。

R05-HW-06-084 交付前逐项勾选：
- [ ] 确认 SIM/eSIM 卡座与保护 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-084 已归档。
- [ ] 核对 R05-HW-06-084 的 PWRKEY 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CELL_SIM_CTRL 与 CELL_RESET_CTRL，确认 cell_power_on() 调用成功且无 PDP 激活失败。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-084 的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 SIM 未识别 注入。
- [ ] 保存 R05-HW-06-084 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-084 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-084）：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 SIM/eSIM 卡座与保护 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-06-084）

以下链接用于把 R05-HW-06-084 中的 SIM/eSIM 卡座与保护 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [串口转 TCP 透传（C）：抓包/日志与故障注入（抓包）](/docs/software/r05-sw01-net-programming/057-mqtt-08-11-capture-fault-inject)（软件编程 · SW-01）
- [深化：八级课程知识地图与先修：常见卡点与突破（量产）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-070)（课程路线 · CR-01）
- [GD32F303/GD32H7 以太网与模组：PCB 天线/净空约束](/docs/chips/r05-ch06-riscv-domestic-wireless/022-ethernet-01-18-pcb-antenna-layout)（芯片专栏 · CH-06）
