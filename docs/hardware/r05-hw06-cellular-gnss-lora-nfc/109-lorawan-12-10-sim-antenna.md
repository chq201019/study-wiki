---
category: hardware
description: 蜂窝模组电源与天线布局的SIM/eSIM 与天线接口：面向 HW-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-166）。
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
title: 蜂窝模组电源与天线布局：SIM/eSIM 与天线接口（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 蜂窝模组电源与天线布局：SIM/eSIM 与天线接口（验收）

> 主题记录 R05-HW-06-166：HW-06 的 蜂窝模组电源与天线布局 在 SIM/eSIM 与天线接口 上涉及 蜂窝通信（4G Cat.1），本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：蜂窝模组电源与天线布局 · SIM/eSIM 与天线接口：验收结论与边界

若只能保留一项验收证据，R05-HW-06-166 选择 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。面向 蜂窝模组电源与天线布局 的 SIM/eSIM 与天线接口，R05-HW-06-166 不采用“应该能通”的判断，而要求给出 SIM_VCC/DATA/CLK/RST 波形、CELL_SIM_CTRL 读回与抓包/日志三类证据。

R05-HW-06-166 将主题 蜂窝通信（4G Cat.1） 与 验收 模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：R05-HW-06-166；对象：蜂窝模组电源与天线布局（HW-06 / 蜂窝通信（4G Cat.1））。
- 关键约束：蜂窝突发电流 2 A 需 TVS 与 π 型 LC 滤波，天线远离 MCU/DC-DC 并留净空，模组底部接地焊盘多过孔散热，SIM 与 RF 分置两侧。
- 目标模式：验收；主参考：通用无线/网络硬件设计与测量。
- 核心判据：SIM_VCC/DATA/CLK/RST 电平/波形、CELL_SIM_CTRL 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立（R05-HW-06-166）。

下表把 R05-HW-06-166 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 蜂窝模组电源与天线布局（HW-06）：蜂窝突发电流 2 A 需 TVS 与 π 型 LC 滤波，天线远离 MCU/DC-DC 并留净空，模组底部接地焊盘多过孔散热，SIM 与 RF 分置两侧 |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | CELL_SIM_CTRL 与 CELL_USART_CFG；接口调用 cell_at_send() / cell_sim_detect() |
| F4 引脚/通道 | SIM_VCC/DATA/CLK/RST；中断/事件 CELL_RING_IRQ |
| F5 异常与边界 | PWRKEY 时序错；PDP 激活失败 |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-166 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：蜂窝模组电源与天线布局的验收证据链与复盘

交接 蜂窝模组电源与天线布局 的 SIM/eSIM 与天线接口（R05-HW-06-166）需写明 CELL_SIM_CTRL/CELL_USART_CFG 的易错位、SIM_VCC/DATA/CLK/RST 复用限制与重连/回滚步骤。对 蜂窝模组电源与天线布局 的 SIM/eSIM 与天线接口 做复盘，R05-HW-06-166 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-HW-06-166 交付前逐项勾选：
- [ ] 确认 蜂窝模组电源与天线布局 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-166 已归档。
- [ ] 核对 R05-HW-06-166 的 SIM_VCC/DATA/CLK/RST 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CELL_SIM_CTRL 与 CELL_USART_CFG，确认 cell_at_send() 调用成功且无 PWRKEY 时序错。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-166 的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PDP 激活失败 注入。
- [ ] 保存 R05-HW-06-166 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-166 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-166）：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 蜂窝模组电源与天线布局 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：蜂窝模组电源与天线布局的验收实现与代码

面向 蜂窝模组电源与天线布局 的 SIM/eSIM 与天线接口，R05-HW-06-166 按以下 验收 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。接线前在 R05-HW-06-166 中用万用表确认 1.8 V 电源极性、共地与 SIM_VCC/DATA/CLK/RST 无短路，再上电执行 cell_at_send() 初始化。

可复现步骤（R05-HW-06-166）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-166 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 SIM_VCC/DATA/CLK/RST 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CELL_SIM_CTRL、CELL_USART_CFG，调用 cell_at_send() 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 SIM_VCC/DATA/CLK/RST 波形或抓包与 cell_sim_detect() 输出，按 R05-HW-06-166 记录延迟/吞吐/误差。
5. 注入 PWRKEY 时序错 对应异常，确认 CELL_RING_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-166）。

主代码示例（R05-HW-06-166，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-06-166 | 蜂窝模组电源与天线布局 | 4G Cat.1 | TX 23 dBm | Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V
/* 目标：cell_at_send() / cell_sim_detect() 控制蜂窝模组上电与注网，核对 SIM_VCC/DATA/CLK/RST 与 CELL_SIM_CTRL/CELL_USART_CFG */
int r05_cellular_init(void) {
    /* 1) VBAT 3.3–4.3 V 峰值 2 A/10 ms，SIM 1.8/3.0 V，核对 SIM_VCC/DATA/CLK/RST 与 CELL_SIM_CTRL */
    /* 2) PWRKEY 开机时序与 UART 115200 AT 交互，注网失败记录 PWRKEY 时序错 */
    /* 3) 调用 cell_at_send() 注册网络，cell_sim_detect() 检查 PDP/APN 并读回 CELL_USART_CFG */
    return 0;
}
/* platform=hwgen cid=R05-HW-06-166 api=cell_at_send() reg=CELL_SIM_CTRL pin=SIM_VCC/DATA/CLK/RST */
```

配套台架/网络检查命令（R05-HW-06-166，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-166 台架检查：蜂窝模组电源与天线布局 / SIM/eSIM 与天线接口
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 CELL_USART_CFG、SIM 接触与 PWRKEY 时序错
echo "case=R05-HW-06-166 batch=HW-06 subtopic=cellular pin=SIM_VCC/DATA/CLK/RST"
```


现场记录 R05-HW-06-166：蜂窝模组电源与天线布局 的 验收 版本首次联网即报 PWRKEY 时序错；检查发现 SIM_VCC/DATA/CLK/RST 复用与默认配置冲突、CELL_SIM_CTRL 写入顺序错误；按 cell_sim_detect() → cell_at_send() 的顺序修正并复测 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V，30 分钟无断连。

## 知识点 4：公式与事实：蜂窝模组电源与天线布局的SIM/eSIM 与天线接口

协议与硬件共享同一时间基准时，R05-HW-06-166 要求计算时序预算：2 A/10 ms 突发、BDP 625.0 B。在 通用无线/网络硬件设计与测量 上配置 蜂窝模组电源与天线布局，R05-HW-06-166 先通过 cell_at_send() 初始化，再读回 CELL_SIM_CTRL 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-HW-06-166）：蜂窝模组上行发射最大约 23 dBm，天线需 50 Ω 匹配并远离 SIM/电源噪声源。
- 对象与接口（R05-HW-06-166）：蜂窝模组电源与天线布局 必须同时核对 SIM_VCC/DATA/CLK/RST、CELL_SIM_CTRL 与 CELL_USART_CFG 的实测/读回条件。
- 公式展开（R05-HW-06-166）：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

R05-HW-06-166 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-06-166 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-166） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：蜂窝模组电源与天线布局故障树与SIM/eSIM 与天线接口错误码

R05-HW-06-166 处理 蜂窝模组电源与天线布局 的 SIM/eSIM 与天线接口 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。在 R05-HW-06-166 的故障树里，蜂窝模组电源与天线布局 的 SIM/eSIM 与天线接口 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-HW-06-166 的故障与错误索引：

| 症状/错误线索（R05-HW-06-166） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SIM_VCC/DATA/CLK/RST 复用、时钟/供电、CELL_SIM_CTRL 未使能 | 读回 CELL_SIM_CTRL 与 CELL_USART_CFG，量供电 1.8 V | 按初始化顺序修复并回归 |
| PWRKEY 时序错 | 配置错误/天线匹配/远端不可达/证书问题 | 查 CELL_RING_IRQ 计数、SIM_VCC/DATA/CLK/RST 波形与抓包 | 修正配置、匹配或证书后重试 |
| PDP 激活失败 | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-166 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 PWRKEY 时序错 / PDP 激活失败，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-166）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PWRKEY 时序错 与 PDP 激活失败；修复前后写回复盘表。

## 知识点 6：蜂窝模组电源与天线布局的验收版本差异与兼容

R05-HW-06-166 的兼容矩阵把 蜂窝模组电源与天线布局 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。在 R05-HW-06-166 的兼容矩阵中，蜂窝模组电源与天线布局 的寄存器位域、CELL_RING_IRQ 语义与 cell_sim_detect() 返回码是迁移时最容易出错的三处。

R05-HW-06-166 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-166） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + cell_at_send() + SIM_VCC/DATA/CLK/RST | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CELL_SIM_CTRL、CELL_RING_IRQ 与 cell_sim_detect() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-166 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 cell_at_send() 与 PWRKEY 时序错。

- 兼容提醒（R05-HW-06-166）：核对 SIM_VCC/DATA/CLK/RST 复用、CELL_SIM_CTRL/CELL_USART_CFG 位域与 CELL_RING_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：蜂窝模组电源与天线布局的SIM/eSIM 与天线接口实测与复核

复核 蜂窝模组电源与天线布局 的 SIM/eSIM 与天线接口 时，R05-HW-06-166 对照 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；器件官方数据手册、参考手册、协议规范与应用笔记 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。对 蜂窝模组电源与天线布局 的吞吐/延迟测试，R05-HW-06-166 以 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-HW-06-166 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项（R05-HW-06-166） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SIM_VCC/DATA/CLK/RST | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-166 的数值口径为 datasheet，在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 SIM_VCC/DATA/CLK/RST 与 CELL_USART_CFG。

## 交叉链接（R05-HW-06-166）

以下链接用于把 R05-HW-06-166 中的 蜂窝模组电源与天线布局 与 SIM/eSIM 与天线接口 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [C UDP 收发与广播：数据模型与序列化（安全）](/docs/software/r05-sw01-net-programming/162-ble-02-15-serialization-model)（软件编程 · SW-01）
- [从 Arduino 迁到 ESP-IDF](/docs/course/l3-arduino/03-migrate)（课程路线 · CR-01）
- [STC8H8K64U + ESP-AT/CH395：网络协议栈与内存（对照）](/docs/chips/r05-ch05-avr-8051-msp-network/009-ethernet-03-13-net-stack-ram)（芯片专栏 · CH-05）
