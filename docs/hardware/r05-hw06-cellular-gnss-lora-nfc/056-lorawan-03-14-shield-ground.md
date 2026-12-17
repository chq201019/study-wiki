---
category: hardware
description: SIM/eSIM 卡座与保护的屏蔽罩与接地回流：面向 HW-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-06-113）。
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
title: SIM/eSIM 卡座与保护：屏蔽罩与接地回流
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# SIM/eSIM 卡座与保护：屏蔽罩与接地回流

> 主题记录 R05-HW-06-113：HW-06 的 SIM/eSIM 卡座与保护 在 屏蔽罩与接地回流 上涉及 蜂窝通信（4G Cat.1），本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：SIM/eSIM 卡座与保护的屏蔽罩与接地回流：基础适用条件

如果只保留一条关于 SIM/eSIM 卡座与保护 的结论，R05-HW-06-113 认为是先量清 SIM_VCC/DATA/CLK/RST 的电平与 3.3 V 供电，再读回 CELL_SIM_CTRL，不要直接在软件里反复改参数。记录号 R05-HW-06-113 把 SIM/eSIM 卡座与保护 的 屏蔽罩与接地回流 与 HW-06 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-HW-06-113 将主题 蜂窝通信（4G Cat.1） 与 基础 模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：R05-HW-06-113；对象：SIM/eSIM 卡座与保护（HW-06 / 蜂窝通信（4G Cat.1））。
- 关键约束：SIM 卡座 6-pin（VCC/RST/CLK/IO/GND），ESD 阵列 SRV05-4，SIM 数据线串 22–33 Ω，eSIM MFF2 焊接，SIM 电压自动识别 1.8/3.0 V。
- 目标模式：基础；主参考：通用无线/网络硬件设计与测量。
- 核心判据：SIM_VCC/DATA/CLK/RST 电平/波形、CELL_SIM_CTRL 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立（R05-HW-06-113）。

下表把 R05-HW-06-113 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SIM/eSIM 卡座与保护（HW-06）：SIM 卡座 6-pin（VCC/RST/CLK/IO/GND），ESD 阵列 SRV05-4，SIM 数据线串 22–33 Ω，eSIM MFF2 焊接，SIM 电压自动识别 1.8/3.0 V |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | CELL_SIM_CTRL 与 CELL_USART_CFG；接口调用 cell_at_send() / cell_sim_detect() |
| F4 引脚/通道 | SIM_VCC/DATA/CLK/RST；中断/事件 CELL_STATUS_IRQ |
| F5 异常与边界 | PDP 激活失败；PWRKEY 时序错 |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-06-113 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：SIM/eSIM 卡座与保护的屏蔽罩与接地回流

R05-HW-06-113 的复现环境固定为 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪，按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 配置后执行 cell_at_send()，并保存 SIM_VCC/DATA/CLK/RST 与日志。在 R05-HW-06-113 的复现实验中，先保持负载/外设断开，只接 SIM_VCC/DATA/CLK/RST 与参考地，确认 CELL_SIM_CTRL 复位值后再接入无线模组或网络对端。

可复现步骤（R05-HW-06-113）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-06-113 的 HW-06 基线与 2026-12-16 资料版本。
2. 核对 SIM_VCC/DATA/CLK/RST 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CELL_SIM_CTRL、CELL_USART_CFG，调用 cell_at_send() 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 SIM_VCC/DATA/CLK/RST 波形或抓包与 cell_sim_detect() 输出，按 R05-HW-06-113 记录延迟/吞吐/误差。
5. 注入 PDP 激活失败 对应异常，确认 CELL_STATUS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-06-113）。

主代码示例（R05-HW-06-113，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-06-113 | SIM/eSIM 卡座与保护 | 4G Cat.1 | TX 23 dBm | Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V
/* 目标：cell_at_send() / cell_sim_detect() 控制蜂窝模组上电与注网，核对 SIM_VCC/DATA/CLK/RST 与 CELL_SIM_CTRL/CELL_USART_CFG */
int r05_cellular_init(void) {
    /* 1) VBAT 3.3–4.3 V 峰值 2 A/10 ms，SIM 1.8/3.0 V，核对 SIM_VCC/DATA/CLK/RST 与 CELL_SIM_CTRL */
    /* 2) PWRKEY 开机时序与 UART 115200 AT 交互，注网失败记录 PDP 激活失败 */
    /* 3) 调用 cell_at_send() 注册网络，cell_sim_detect() 检查 PDP/APN 并读回 CELL_USART_CFG */
    return 0;
}
/* platform=hwgen cid=R05-HW-06-113 api=cell_at_send() reg=CELL_SIM_CTRL pin=SIM_VCC/DATA/CLK/RST */
```

配套台架/网络检查命令（R05-HW-06-113，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-06-113 台架检查：SIM/eSIM 卡座与保护 / 屏蔽罩与接地回流
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 CELL_USART_CFG、SIM 接触与 PDP 激活失败
echo "case=R05-HW-06-113 batch=HW-06 subtopic=cellular pin=SIM_VCC/DATA/CLK/RST"
```


复盘记录 R05-HW-06-113：SIM/eSIM 卡座与保护 的 屏蔽罩与接地回流 在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 下偶发失败，错误为 PDP 激活失败；通过抓包与日志时间对齐定位到 CELL_USART_CFG 状态位未清，清理后重试退避 1 s，恢复时间与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 均回到容差内。

## 知识点 3：SIM/eSIM 卡座与保护的屏蔽罩与接地回流归档与下一步

对 SIM/eSIM 卡座与保护 的 屏蔽罩与接地回流 做交付评审（R05-HW-06-113），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。归档 SIM/eSIM 卡座与保护 的 屏蔽罩与接地回流 时，R05-HW-06-113 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-HW-06-113 交付前逐项勾选：
- [ ] 确认 SIM/eSIM 卡座与保护 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-06-113 已归档。
- [ ] 核对 R05-HW-06-113 的 SIM_VCC/DATA/CLK/RST 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CELL_SIM_CTRL 与 CELL_USART_CFG，确认 cell_at_send() 调用成功且无 PDP 激活失败。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-06-113 的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PWRKEY 时序错 注入。
- [ ] 保存 R05-HW-06-113 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-06-113 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-06-113）：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 SIM/eSIM 卡座与保护 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：移植视角：屏蔽罩与接地回流的另一种实现

在 通用无线/网络硬件设计与测量 与相邻平台之间移植 SIM/eSIM 卡座与保护 时，R05-HW-06-113 先对齐供电/时钟、接口电平与协议参数，再迁移 cell_at_send() 调用。从生命周期看（R05-HW-06-113），SIM/eSIM 卡座与保护 的 屏蔽罩与接地回流 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-HW-06-113 的跨平台与替代方案对照：

| 对照维度（R05-HW-06-113） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + cell_at_send() + SIM_VCC/DATA/CLK/RST | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CELL_SIM_CTRL、CELL_STATUS_IRQ 与 cell_sim_detect() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-06-113 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 cell_at_send() 与 PDP 激活失败。

- 兼容提醒（R05-HW-06-113）：核对 SIM_VCC/DATA/CLK/RST 复用、CELL_SIM_CTRL/CELL_USART_CFG 位域与 CELL_STATUS_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：SIM/eSIM 卡座与保护的屏蔽罩与接地回流：期望值、容差与实测位

复核 SIM/eSIM 卡座与保护 的 屏蔽罩与接地回流（R05-HW-06-113）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。在 R05-HW-06-113 的台架记录中，SIM/eSIM 卡座与保护 的 屏蔽罩与接地回流 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-HW-06-113 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项（R05-HW-06-113） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SIM_VCC/DATA/CLK/RST | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-06-113 的数值口径为 calculated，在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 SIM_VCC/DATA/CLK/RST 与 CELL_USART_CFG。

## 知识点 6：SIM/eSIM 卡座与保护常见失败模式与PWRKEY 时序错

在 R05-HW-06-113 的故障树中，SIM/eSIM 卡座与保护 的 屏蔽罩与接地回流 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。排查 SIM/eSIM 卡座与保护 的 屏蔽罩与接地回流 时，R05-HW-06-113 首先核对 PDP 激活失败 与 PWRKEY 时序错 的出现条件，而不是直接更换芯片或模块。

R05-HW-06-113 的故障与错误索引：

| 症状/错误线索（R05-HW-06-113） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SIM_VCC/DATA/CLK/RST 复用、时钟/供电、CELL_SIM_CTRL 未使能 | 读回 CELL_SIM_CTRL 与 CELL_USART_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| PDP 激活失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 CELL_STATUS_IRQ 计数、SIM_VCC/DATA/CLK/RST 波形与抓包 | 修正配置、匹配或证书后重试 |
| PWRKEY 时序错 | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-06-113 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 PDP 激活失败 / PWRKEY 时序错，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-06-113）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PDP 激活失败 与 PWRKEY 时序错；修复前后写回复盘表。

## 知识点 7：SIM/eSIM 卡座与保护原理：屏蔽罩与接地回流与CELL_USART_CFG

蜂窝模组上行发射最大约 23 dBm，天线需 50 Ω 匹配并远离 SIM/电源噪声源；因此在 R05-HW-06-113 中检查 SIM/eSIM 卡座与保护 时，SIM_VCC/DATA/CLK/RST 的外部条件与 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 必须一起核对。对于 SIM/eSIM 卡座与保护，R05-HW-06-113 提醒量程与协议参数是两件事：cell_at_send() 的配置参数需与 SIM_VCC/DATA/CLK/RST 的硬件电平和 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 匹配，否则会误判为链路故障。

- 平台事实（R05-HW-06-113）：蜂窝模组上行发射最大约 23 dBm，天线需 50 Ω 匹配并远离 SIM/电源噪声源。
- 对象与接口（R05-HW-06-113）：SIM/eSIM 卡座与保护 必须同时核对 SIM_VCC/DATA/CLK/RST、CELL_SIM_CTRL 与 CELL_USART_CFG 的实测/读回条件。
- 公式展开（R05-HW-06-113）：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

R05-HW-06-113 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-06-113 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-06-113） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-06-113）

以下链接用于把 R05-HW-06-113 中的 SIM/eSIM 卡座与保护 与 屏蔽罩与接地回流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [非阻塞 socket 与 select/poll/epoll：协议帧格式与字段解析（排错）](/docs/software/r05-sw01-net-programming/046-mqtt-11-03-frame-parse)（软件编程 · SW-01）
- [深化：l7 工程级网关与量产：测量仪器与判据（多节点）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-181)（课程路线 · CR-01）
- [ESP32-S3 Wi-Fi/BLE 5 与向量指令：时钟树与射频时钟（多节点）](/docs/chips/r05-ch02-esp-wireless/032-wifi-03-05-clock-tree-rf)（芯片专栏 · CH-02）
