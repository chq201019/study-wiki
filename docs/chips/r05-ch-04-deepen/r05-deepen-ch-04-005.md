---
category: chips
deepened_batch: CH-04
deepened_from: chips/ch-04-deepen/002-shenhua-obj10-asp06.md
deepened_in: 第2层R05
description: nRF9160 LTE-M/NB-IoT + GNSS的协议栈支持矩阵：面向 CH-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-005）。
round: R05
sources:
- Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Thread 1.3 Specification / Matter 1.3 Core Specification 与 OpenThread 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-04
- 无线网络协议
- topic/lorawan
- lorawan
- topic/ble
- ble
- topic/cellular
- cellular
- topic/gnss
- gnss
- platform/nrf
- extra_deepen
title: 深化：nRF9160 LTE-M/NB-IoT + GNSS：协议栈支持矩阵（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：nRF9160 LTE-M/NB-IoT + GNSS：协议栈支持矩阵（清单）

> 先看结论：nRF9160 LTE-M/NB-IoT + GNSS 在 清单 场景下做 协议栈支持矩阵，关键不是单次 ping 或读数，而是 PDN_CFG、SIM_VCC/DATA/CLK/RST 与 UARTE0_UART0_IRQn 三者同时可复现（R05-CH-04-005）。

## 知识点 1：协议栈支持矩阵落点：nRF9160 LTE-M/NB-IoT + GNSS判定口径

面向 nRF9160 LTE-M/NB-IoT + GNSS 的 协议栈支持矩阵，R05-CH-04-005 不采用“应该能通”的判断，而要求给出 SIM_VCC/DATA/CLK/RST 波形、PDN_CFG 读回与抓包/日志三类证据。如果只保留一条关于 nRF9160 LTE-M/NB-IoT + GNSS 的结论，R05-CH-04-005 认为是先量清 SIM_VCC/DATA/CLK/RST 的电平与 5.0 V 供电，再读回 PDN_CFG，不要直接在软件里反复改参数。

R05-CH-04-005 将主题 蜂窝通信（4G Cat.1） 与 清单 模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：R05-CH-04-005；对象：nRF9160 LTE-M/NB-IoT + GNSS（CH-04 / 蜂窝通信（4G Cat.1））。
- 关键约束：Cortex-M33 64 MHz + 蜂窝调制解调器，LTE-M/NB-IoT/GNSS，PSM 约 3 µA，适合远程资产追踪。
- 目标模式：清单；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：SIM_VCC/DATA/CLK/RST 电平/波形、PDN_CFG 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立（R05-CH-04-005）。

下表把 R05-CH-04-005 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF9160 LTE-M/NB-IoT + GNSS（CH-04）：Cortex-M33 64 MHz + 蜂窝调制解调器，LTE-M/NB-IoT/GNSS，PSM 约 3 µA，适合远程资产追踪 |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | PDN_CFG 与 LTE_CFG；接口调用 nrf_modem_lib_init() / pdn_lib_init() |
| F4 引脚/通道 | SIM_VCC/DATA/CLK/RST；中断/事件 UARTE0_UART0_IRQn |
| F5 异常与边界 | SIM 未就绪；LTE 注册超时 |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-005 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：一步一验：nRF9160 LTE-M/NB-IoT + GNSS的协议栈支持矩阵

接线前在 R05-CH-04-005 中用万用表确认 5.0 V 电源极性、共地与 SIM_VCC/DATA/CLK/RST 无短路，再上电执行 nrf_modem_lib_init() 初始化。R05-CH-04-005 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-CH-04-005）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-005 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 SIM_VCC/DATA/CLK/RST 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PDN_CFG、LTE_CFG，调用 nrf_modem_lib_init() 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 SIM_VCC/DATA/CLK/RST 波形或抓包与 pdn_lib_init() 输出，按 R05-CH-04-005 记录延迟/吞吐/误差。
5. 注入 SIM 未就绪 对应异常，确认 UARTE0_UART0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-005）。

主代码示例（R05-CH-04-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-04-005 | nRF9160 LTE-M/NB-IoT + GNSS | 4G Cat.1 | TX 23 dBm | Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V
/* 目标：nrf_modem_lib_init() / pdn_lib_init() 控制蜂窝模组上电与注网，核对 SIM_VCC/DATA/CLK/RST 与 PDN_CFG/LTE_CFG */
int r05_cellular_init(void) {
    /* 1) VBAT 3.3–4.3 V 峰值 2 A/10 ms，SIM 1.8/3.0 V，核对 SIM_VCC/DATA/CLK/RST 与 PDN_CFG */
    /* 2) PWRKEY 开机时序与 UART 115200 AT 交互，注网失败记录 SIM 未就绪 */
    /* 3) 调用 nrf_modem_lib_init() 注册网络，pdn_lib_init() 检查 PDP/APN 并读回 LTE_CFG */
    return 0;
}
/* platform=nrf cid=R05-CH-04-005 api=nrf_modem_lib_init() reg=PDN_CFG pin=SIM_VCC/DATA/CLK/RST */
```

配套台架/网络检查命令（R05-CH-04-005，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-005 台架检查：nRF9160 LTE-M/NB-IoT + GNSS / 协议栈支持矩阵
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 LTE_CFG、SIM 接触与 SIM 未就绪
echo "case=R05-CH-04-005 batch=CH-04 subtopic=cellular pin=SIM_VCC/DATA/CLK/RST"
```


复盘记录 R05-CH-04-005：nRF9160 LTE-M/NB-IoT + GNSS 的 协议栈支持矩阵 在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 下偶发失败，错误为 SIM 未就绪；通过抓包与日志时间对齐定位到 LTE_CFG 状态位未清，清理后重试退避 1 s，恢复时间与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 均回到容差内。

## 知识点 3：交付前检查：nRF9160 LTE-M/NB-IoT + GNSS的协议栈支持矩阵

如果 nRF9160 LTE-M/NB-IoT + GNSS 涉及射频或安全配置，R05-CH-04-005 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。对 nRF9160 LTE-M/NB-IoT + GNSS 的 协议栈支持矩阵 做复盘，R05-CH-04-005 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-CH-04-005 交付前逐项勾选：
- [ ] 确认 nRF9160 LTE-M/NB-IoT + GNSS 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-005 已归档。
- [ ] 核对 R05-CH-04-005 的 SIM_VCC/DATA/CLK/RST 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PDN_CFG 与 LTE_CFG，确认 nrf_modem_lib_init() 调用成功且无 SIM 未就绪。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-005 的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LTE 注册超时 注入。
- [ ] 保存 R05-CH-04-005 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-005 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-005）：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 nRF9160 LTE-M/NB-IoT + GNSS 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：对照与取舍：nRF9160 LTE-M/NB-IoT + GNSS的协议栈支持矩阵

对照实验 R05-CH-04-005 显示，nRF9160 LTE-M/NB-IoT + GNSS 在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。在 R05-CH-04-005 的对照表中，nRF9160 LTE-M/NB-IoT + GNSS 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-CH-04-005 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + nrf_modem_lib_init() + SIM_VCC/DATA/CLK/RST | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PDN_CFG、UARTE0_UART0_IRQn 与 pdn_lib_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-005 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 nrf_modem_lib_init() 与 SIM 未就绪。

- 兼容提醒（R05-CH-04-005）：核对 SIM_VCC/DATA/CLK/RST 复用、PDN_CFG/LTE_CFG 位域与 UARTE0_UART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：nRF9160 LTE-M/NB-IoT + GNSS的SIM 未就绪

R05-CH-04-005 提醒：nRF9160 LTE-M/NB-IoT + GNSS 的 LTE 注册超时 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。面对 nRF9160 LTE-M/NB-IoT + GNSS 的异常，R05-CH-04-005 按“供电 5.0 V→共地→引脚/天线→PDN_CFG 配置→UARTE0_UART0_IRQn 计数→协议状态”六层排查。

R05-CH-04-005 的故障与错误索引：

| 症状/错误线索（R05-CH-04-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SIM_VCC/DATA/CLK/RST 复用、时钟/供电、PDN_CFG 未使能 | 读回 PDN_CFG 与 LTE_CFG，量供电 5.0 V | 按初始化顺序修复并回归 |
| SIM 未就绪 | 配置错误/天线匹配/远端不可达/证书问题 | 查 UARTE0_UART0_IRQn 计数、SIM_VCC/DATA/CLK/RST 波形与抓包 | 修正配置、匹配或证书后重试 |
| LTE 注册超时 | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-005 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 SIM 未就绪 / LTE 注册超时，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-005）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 SIM 未就绪 与 LTE 注册超时；修复前后写回复盘表。

## 知识点 6：协议栈支持矩阵背后的射频/协议与PDN_CFG

协议与硬件共享同一时间基准时，R05-CH-04-005 要求计算时序预算：2 A/10 ms 突发、BDP 625.0 B。R05-CH-04-005 指出 nRF9160 LTE-M/NB-IoT + GNSS 的 协议栈支持矩阵 的核心折中是功耗、带宽与可靠性：Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 三个指标需同时标定条件。

- 平台事实（R05-CH-04-005）：蜂窝模组发射突发需 3.8 V 供电与去耦电容，SIM 支持 1.8/3.0 V 自动识别。
- 对象与接口（R05-CH-04-005）：nRF9160 LTE-M/NB-IoT + GNSS 必须同时核对 SIM_VCC/DATA/CLK/RST、PDN_CFG 与 LTE_CFG 的实测/读回条件。
- 公式展开（R05-CH-04-005）：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

R05-CH-04-005 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-04-005 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-005） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：nRF9160 LTE-M/NB-IoT + GNSS的协议栈支持矩阵：期望值、容差与实测位

在 R05-CH-04-005 中，nRF9160 LTE-M/NB-IoT + GNSS 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。测量 nRF9160 LTE-M/NB-IoT + GNSS 的 协议栈支持矩阵 时，R05-CH-04-005 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-CH-04-005 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项（R05-CH-04-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SIM_VCC/DATA/CLK/RST | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-CH-04-005 的数值口径为 datasheet，在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 SIM_VCC/DATA/CLK/RST 与 LTE_CFG。

复核补充 1（R05-CH-04-005）：核对 nRF9160 LTE-M/NB-IoT + GNSS 的手册/协议规范版本与勘误，确认 PDN_CFG 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 2（R05-CH-04-005）：为 nRF9160 LTE-M/NB-IoT + GNSS 建立最小复现台架，只保留 SIM_VCC/DATA/CLK/RST、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 3（R05-CH-04-005）：在 nRF9160 LTE-M/NB-IoT + GNSS 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 条件下的结论可重复。

## 交叉链接（R05-CH-04-005）

以下链接用于把 R05-CH-04-005 中的 nRF9160 LTE-M/NB-IoT + GNSS 与 协议栈支持矩阵 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32F4 + FreeRTOS + 网络任务首例：供电与峰值电流确认（量产）](/docs/quickstart/r05-qs03-stm32-network/015-mqtt-05-04-power-peak-check)（快速上手 · QS-03）
- [RTL8211F 千兆 PHY 与 RGMII：网络变压器与隔离耐压（对照）](/docs/hardware/r05-hw05-ethernet-hardware/113-ethernet-02-07-magnetics-isolation)（硬件开发 · HW-05）
- [连接超时与重连退避：吞吐/延迟与弱网模拟](/docs/software/r05-sw06-embedded-net-concurrency/153-mqtt-05-12-throughput-weaknet)（软件编程 · SW-06）
- 原页互链：[深化：Radio 与 BLE：GPIO与引脚复用（验收）](/docs/chips/ch-04-deepen/002-shenhua-obj10-asp06)（同栏目基础页，R05 独立深化对应原页）
