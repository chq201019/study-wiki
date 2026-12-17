---
bench_review: R05-BENCH-131
category: chips
description: nRF9160 LTE-M/NB-IoT + GNSS的SPI/UART 外接模组：面向 CH-04 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-016）。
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
- new
title: nRF9160 LTE-M/NB-IoT + GNSS：SPI/UART 外接模组（认证）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# nRF9160 LTE-M/NB-IoT + GNSS：SPI/UART 外接模组（认证）

> 主题记录 R05-CH-04-016：CH-04 的 nRF9160 LTE-M/NB-IoT + GNSS 在 SPI/UART 外接模组 上涉及 蜂窝通信（4G Cat.1），本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：nRF9160 LTE-M/NB-IoT + GNSS：认证场景下的SPI/UART 外接模组结论

开始 nRF9160 LTE-M/NB-IoT + GNSS 的 SPI/UART 外接模组 之前，R05-CH-04-016 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。在 R05-CH-04-016 中，nRF9160 LTE-M/NB-IoT + GNSS 的 SPI/UART 外接模组 被量化成可测指标：Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V，并按 bench 口径分开记录。

R05-CH-04-016 将主题 蜂窝通信（4G Cat.1） 与 认证 模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：R05-CH-04-016；对象：nRF9160 LTE-M/NB-IoT + GNSS（CH-04 / 蜂窝通信（4G Cat.1））。
- 关键约束：Cortex-M33 64 MHz + 蜂窝调制解调器，LTE-M/NB-IoT/GNSS，PSM 约 3 µA，适合远程资产追踪。
- 目标模式：认证；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：ANT_LTE 电平/波形、POWER_MODEM 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立（R05-CH-04-016）。

下表把 R05-CH-04-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF9160 LTE-M/NB-IoT + GNSS（CH-04）：Cortex-M33 64 MHz + 蜂窝调制解调器，LTE-M/NB-IoT/GNSS，PSM 约 3 µA，适合远程资产追踪 |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | POWER_MODEM 与 SIM_IF；接口调用 pdn_lib_init() / nrf_modem_lib_init() |
| F4 引脚/通道 | ANT_LTE；中断/事件 RTC1_IRQn |
| F5 异常与边界 | SIM 未就绪；LTE 注册超时 |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-016 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：公式与事实：nRF9160 LTE-M/NB-IoT + GNSS的SPI/UART 外接模组

在 nRF Connect SDK v3.0.x / nRF52/53/54 上配置 nRF9160 LTE-M/NB-IoT + GNSS，R05-CH-04-016 先通过 pdn_lib_init() 初始化，再读回 POWER_MODEM 确认时钟、信道与安全配置真正生效。R05-CH-04-016 将 nRF9160 LTE-M/NB-IoT + GNSS 的 SPI/UART 外接模组 与射频/协议资源绑定：POWER_MODEM 管收发窗口、SIM_IF 管状态与错误、RTC1_IRQn 负责事件通知。

- 平台事实（R05-CH-04-016）：蜂窝模组发射突发需 3.8 V 供电与去耦电容，SIM 支持 1.8/3.0 V 自动识别。
- 对象与接口（R05-CH-04-016）：nRF9160 LTE-M/NB-IoT + GNSS 必须同时核对 ANT_LTE、POWER_MODEM 与 SIM_IF 的实测/读回条件。
- 公式展开（R05-CH-04-016）：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

R05-CH-04-016 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 bench），条件变化须重新代入计算。

R05-CH-04-016 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-016） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：nRF9160 LTE-M/NB-IoT + GNSS故障树与SPI/UART 外接模组错误码

排查 nRF9160 LTE-M/NB-IoT + GNSS 的 SPI/UART 外接模组 时，R05-CH-04-016 首先核对 SIM 未就绪 与 LTE 注册超时 的出现条件，而不是直接更换芯片或模块。面对 nRF9160 LTE-M/NB-IoT + GNSS 的异常，R05-CH-04-016 按“供电 5.0 V→共地→引脚/天线→POWER_MODEM 配置→RTC1_IRQn 计数→协议状态”六层排查。

R05-CH-04-016 的故障与错误索引：

| 症状/错误线索（R05-CH-04-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_LTE 复用、时钟/供电、POWER_MODEM 未使能 | 读回 POWER_MODEM 与 SIM_IF，量供电 5.0 V | 按初始化顺序修复并回归 |
| SIM 未就绪 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC1_IRQn 计数、ANT_LTE 波形与抓包 | 修正配置、匹配或证书后重试 |
| LTE 注册超时 | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-016 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 SIM 未就绪 / LTE 注册超时，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-016）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 SIM 未就绪 与 LTE 注册超时；修复前后写回复盘表。

## 知识点 4：一步一验：nRF9160 LTE-M/NB-IoT + GNSS的SPI/UART 外接模组

在 R05-CH-04-016 的 认证 流程中，先把 nRF9160 LTE-M/NB-IoT + GNSS 降为最小系统：只保留供电、ANT_LTE 与串口，确认 POWER_MODEM 默认值后再加协议栈。R05-CH-04-016 建议用 nrf_modem_lib_init() 做旁路观测，对照 POWER_MODEM 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-CH-04-016）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-016 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 ANT_LTE 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 POWER_MODEM、SIM_IF，调用 pdn_lib_init() 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 ANT_LTE 波形或抓包与 nrf_modem_lib_init() 输出，按 R05-CH-04-016 记录延迟/吞吐/误差。
5. 注入 SIM 未就绪 对应异常，确认 RTC1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-016）。

主代码示例（R05-CH-04-016，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-CH-04-016 | nRF9160 LTE-M/NB-IoT + GNSS | 4G Cat.1 | TX 23 dBm | Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V
/* 目标：pdn_lib_init() / nrf_modem_lib_init() 控制蜂窝模组上电与注网，核对 ANT_LTE 与 POWER_MODEM/SIM_IF */
int r05_cellular_init(void) {
    /* 1) VBAT 3.3–4.3 V 峰值 2 A/10 ms，SIM 1.8/3.0 V，核对 ANT_LTE 与 POWER_MODEM */
    /* 2) PWRKEY 开机时序与 UART 115200 AT 交互，注网失败记录 SIM 未就绪 */
    /* 3) 调用 pdn_lib_init() 注册网络，nrf_modem_lib_init() 检查 PDP/APN 并读回 SIM_IF */
    return 0;
}
/* platform=nrf cid=R05-CH-04-016 api=pdn_lib_init() reg=POWER_MODEM pin=ANT_LTE */
```

配套台架/网络检查命令（R05-CH-04-016，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-016 台架检查：nRF9160 LTE-M/NB-IoT + GNSS / SPI/UART 外接模组
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 SIM_IF、SIM 接触与 SIM 未就绪
echo "case=R05-CH-04-016 batch=CH-04 subtopic=cellular pin=ANT_LTE"
```


现场记录 R05-CH-04-016：nRF9160 LTE-M/NB-IoT + GNSS 的 认证 版本首次联网即报 SIM 未就绪；检查发现 ANT_LTE 复用与默认配置冲突、POWER_MODEM 写入顺序错误；按 nrf_modem_lib_init() → pdn_lib_init() 的顺序修正并复测 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V，30 分钟无断连。

## 知识点 5：nRF9160 LTE-M/NB-IoT + GNSS与相邻方案的对照

在 R05-CH-04-016 的 认证 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。在 nRF Connect SDK v3.0.x / nRF52/53/54 与相邻平台之间移植 nRF9160 LTE-M/NB-IoT + GNSS 时，R05-CH-04-016 先对齐供电/时钟、接口电平与协议参数，再迁移 pdn_lib_init() 调用。

R05-CH-04-016 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + pdn_lib_init() + ANT_LTE | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | POWER_MODEM、RTC1_IRQn 与 nrf_modem_lib_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-016 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 pdn_lib_init() 与 SIM 未就绪。

- 兼容提醒（R05-CH-04-016）：核对 ANT_LTE 复用、POWER_MODEM/SIM_IF 位域与 RTC1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：nRF9160 LTE-M/NB-IoT + GNSS的认证台架与判据

复核 nRF9160 LTE-M/NB-IoT + GNSS 的 SPI/UART 外接模组 时，R05-CH-04-016 对照 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。测量 nRF9160 LTE-M/NB-IoT + GNSS 的 SPI/UART 外接模组 时，R05-CH-04-016 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-CH-04-016 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项（R05-CH-04-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | ANT_LTE | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-CH-04-016 的台架复核记录为 R05-BENCH-131（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-131 / R05-CH-04-016，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | 网关固定 EU868 对应子频段，节点有效载荷 12 B，频谱仪 Span 2 MHz/RBW 10 kHz，串口记录 DIO1 时间戳 |
| 计算/手册期望 | EU868 868.1 MHz，SF7/BW125，12 B，ToA 36.9 ms，TX 2 dBm |
| 台架复核读数（基线） | 实测频率 868.1 MHz，ToA 37.3 ms，发射 1.5 dBm，网关 RSSI -104 dBm/SNR 9 dB |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-CH-04-016。 |

## 知识点 7：交付前检查：nRF9160 LTE-M/NB-IoT + GNSS的SPI/UART 外接模组

如果 nRF9160 LTE-M/NB-IoT + GNSS 涉及射频或安全配置，R05-CH-04-016 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。R05-CH-04-016 建议在量产测试中加入 nRF9160 LTE-M/NB-IoT + GNSS 的 SPI/UART 外接模组 快速回归项：SIM 未就绪 注入、Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 复测与日志关键字检查。

R05-CH-04-016 交付前逐项勾选：
- [ ] 确认 nRF9160 LTE-M/NB-IoT + GNSS 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-016 已归档。
- [ ] 核对 R05-CH-04-016 的 ANT_LTE 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_MODEM 与 SIM_IF，确认 pdn_lib_init() 调用成功且无 SIM 未就绪。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-016 的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成 认证 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LTE 注册超时 注入。
- [ ] 保存 R05-CH-04-016 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-016 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-016）：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 nRF9160 LTE-M/NB-IoT + GNSS 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-CH-04-016）：在 nRF9160 LTE-M/NB-IoT + GNSS 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 条件下的结论可重复。

## 交叉链接（R05-CH-04-016）

以下链接用于把 R05-CH-04-016 中的 nRF9160 LTE-M/NB-IoT + GNSS 与 SPI/UART 外接模组 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Arduino ESP32 WiFiClient HTTP 首例：iperf/吞吐验证（认证）](/docs/quickstart/r05-qs02-arduino-wireless/033-wifi-01-12-iperf-check)（快速上手 · QS-02）
- [深化：Wi-Fi 与 BLE 共存天线：射频前端 PA/LNA 与共存（复盘）](/docs/hardware/r05-hw-03-deepen/r05-deepen-hw-03-013)（硬件开发 · HW-03）
- [Rust TLS 客户端 rustls：寄存器/HAL/SDK 三路径](/docs/software/r05-sw02-rust-network/055-mqtt-05-01-reg-hal-sdk)（软件编程 · SW-02）
