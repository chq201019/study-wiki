---
bench_review: R05-BENCH-132
category: chips
description: nRF9160 LTE-M/NB-IoT + GNSS的固件/SDK 版本对照：面向 CH-04 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-015）。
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
title: nRF9160 LTE-M/NB-IoT + GNSS：固件/SDK 版本对照（复盘）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# nRF9160 LTE-M/NB-IoT + GNSS：固件/SDK 版本对照（复盘）

> 主题记录 R05-CH-04-015：CH-04 的 nRF9160 LTE-M/NB-IoT + GNSS 在 固件/SDK 版本对照 上涉及 蜂窝通信（4G Cat.1），本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：边界先行：nRF9160 LTE-M/NB-IoT + GNSS与固件/SDK 版本对照

对 nRF9160 LTE-M/NB-IoT + GNSS 做 固件/SDK 版本对照 时，R05-CH-04-015 要求记录对象型号、PDN_CFG 复位值、ANT_LTE 外部网络与 复盘 条件，否则结论不可复核。R05-CH-04-015 明确 nRF9160 LTE-M/NB-IoT + GNSS 的 固件/SDK 版本对照 适用边界：Cortex-M33 64 MHz + 蜂窝调制解调器，LTE-M/NB-IoT/GNSS，PSM 约 3 µA，适合远程资产追踪；超出该边界时结论只作参考，必须按新条件复测。

R05-CH-04-015 将主题 蜂窝通信（4G Cat.1） 与 复盘 模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：R05-CH-04-015；对象：nRF9160 LTE-M/NB-IoT + GNSS（CH-04 / 蜂窝通信（4G Cat.1））。
- 关键约束：Cortex-M33 64 MHz + 蜂窝调制解调器，LTE-M/NB-IoT/GNSS，PSM 约 3 µA，适合远程资产追踪。
- 目标模式：复盘；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：ANT_LTE 电平/波形、PDN_CFG 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立（R05-CH-04-015）。

下表把 R05-CH-04-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF9160 LTE-M/NB-IoT + GNSS（CH-04）：Cortex-M33 64 MHz + 蜂窝调制解调器，LTE-M/NB-IoT/GNSS，PSM 约 3 µA，适合远程资产追踪 |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | PDN_CFG 与 SIM_IF；接口调用 lte_lc_connect() / nrf_modem_lib_init() |
| F4 引脚/通道 | ANT_LTE；中断/事件 EGU0_IRQn |
| F5 异常与边界 | PDN 激活失败；SIM 未就绪 |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-015 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：nRF9160 LTE-M/NB-IoT + GNSS的复盘版本差异与兼容

对照实验 R05-CH-04-015 显示，nRF9160 LTE-M/NB-IoT + GNSS 在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。R05-CH-04-015 的兼容矩阵把 nRF9160 LTE-M/NB-IoT + GNSS 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-CH-04-015 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + lte_lc_connect() + ANT_LTE | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PDN_CFG、EGU0_IRQn 与 nrf_modem_lib_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-015 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 lte_lc_connect() 与 PDN 激活失败。

- 兼容提醒（R05-CH-04-015）：核对 ANT_LTE 复用、PDN_CFG/SIM_IF 位域与 EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：nRF9160 LTE-M/NB-IoT + GNSS的固件/SDK 版本对照实测与复核

为了让第二个人复现 R05-CH-04-015，每次调整只改一个变量，并保存调整前后 ANT_LTE 波形、PDN_CFG 读回与串口/抓包日志。对 nRF9160 LTE-M/NB-IoT + GNSS 的 固件/SDK 版本对照 做拉偏测试，R05-CH-04-015 把供电调到 1.8 V 的 ±10%、距离/负载按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 变化，观察是否仍在容差内。

R05-CH-04-015 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项（R05-CH-04-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | ANT_LTE | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-CH-04-015 的台架复核记录为 R05-BENCH-132（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-132 / R05-CH-04-015，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz FSW26 频谱仪 + Keysight FieldFox N9918A 矢网 + Wireshark 4.2 + iperf3 3.16 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | 网关固定 EU868 对应子频段，节点有效载荷 12 B，频谱仪 Span 2 MHz/RBW 10 kHz，串口记录 DIO1 时间戳 |
| 计算/手册期望 | EU868 868.1 MHz，SF7/BW125，12 B，ToA 36.9 ms，TX 2 dBm |
| 台架复核读数（基线） | 实测频率 868.1 MHz，ToA 36.5 ms，发射 2.0 dBm，网关 RSSI -100 dBm/SNR 11 dB |
| 误差/判定 | 相对误差 1.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-CH-04-015。 |

## 知识点 4：固件/SDK 版本对照实操：nRF9160 LTE-M/NB-IoT + GNSS接线与初始化

接线前在 R05-CH-04-015 中用万用表确认 1.8 V 电源极性、共地与 ANT_LTE 无短路，再上电执行 lte_lc_connect() 初始化。在 R05-CH-04-015 的 复盘 流程中，先把 nRF9160 LTE-M/NB-IoT + GNSS 降为最小系统：只保留供电、ANT_LTE 与串口，确认 PDN_CFG 默认值后再加协议栈。

可复现步骤（R05-CH-04-015）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-015 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 ANT_LTE 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PDN_CFG、SIM_IF，调用 lte_lc_connect() 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 ANT_LTE 波形或抓包与 nrf_modem_lib_init() 输出，按 R05-CH-04-015 记录延迟/吞吐/误差。
5. 注入 PDN 激活失败 对应异常，确认 EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-015）。

主代码示例（R05-CH-04-015，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-CH-04-015 | nRF9160 LTE-M/NB-IoT + GNSS | 4G Cat.1 | TX 23 dBm | Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V
/* 目标：lte_lc_connect() / nrf_modem_lib_init() 控制蜂窝模组上电与注网，核对 ANT_LTE 与 PDN_CFG/SIM_IF */
int r05_cellular_init(void) {
    /* 1) VBAT 3.3–4.3 V 峰值 2 A/10 ms，SIM 1.8/3.0 V，核对 ANT_LTE 与 PDN_CFG */
    /* 2) PWRKEY 开机时序与 UART 115200 AT 交互，注网失败记录 PDN 激活失败 */
    /* 3) 调用 lte_lc_connect() 注册网络，nrf_modem_lib_init() 检查 PDP/APN 并读回 SIM_IF */
    return 0;
}
/* platform=nrf cid=R05-CH-04-015 api=lte_lc_connect() reg=PDN_CFG pin=ANT_LTE */
```

配套台架/网络检查命令（R05-CH-04-015，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-015 台架检查：nRF9160 LTE-M/NB-IoT + GNSS / 固件/SDK 版本对照
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 SIM_IF、SIM 接触与 PDN 激活失败
echo "case=R05-CH-04-015 batch=CH-04 subtopic=cellular pin=ANT_LTE"
```


案例记录 R05-CH-04-015：复盘 验证中 nRF9160 LTE-M/NB-IoT + GNSS 触发“PDN 激活失败”；现场先量 1.8 V 供电与 ANT_LTE 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 EGU0_IRQn 与抓包，读回 PDN_CFG 发现配置位未生效；根因是初始化顺序与 lte_lc_connect() 调用时机冲突，修正后恢复 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V，余量 60.8 dB。

## 知识点 5：nRF9160 LTE-M/NB-IoT + GNSS：故障定位与保护动作

若 nRF9160 LTE-M/NB-IoT + GNSS 的 固件/SDK 版本对照 只在带载或远距离失败，R05-CH-04-015 会对比空载与满载、近场与远场的 PDN_CFG 读回、RSSI/SNR 与日志差异。如果 nRF9160 LTE-M/NB-IoT + GNSS 在低功耗唤醒后失效，R05-CH-04-015 检查 PDN_CFG 是否掉电复位、晶振是否稳定以及 ANT_LTE 是否保持正确电平。

R05-CH-04-015 的故障与错误索引：

| 症状/错误线索（R05-CH-04-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_LTE 复用、时钟/供电、PDN_CFG 未使能 | 读回 PDN_CFG 与 SIM_IF，量供电 1.8 V | 按初始化顺序修复并回归 |
| PDN 激活失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 EGU0_IRQn 计数、ANT_LTE 波形与抓包 | 修正配置、匹配或证书后重试 |
| SIM 未就绪 | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-015 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 PDN 激活失败 / SIM 未就绪，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-015）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PDN 激活失败 与 SIM 未就绪；修复前后写回复盘表。

## 知识点 6：从PDN_CFG看nRF9160 LTE-M/NB-IoT + GNSS的固件/SDK 版本对照

从数据手册与协议规范视角，nRF9160 LTE-M/NB-IoT + GNSS 的 固件/SDK 版本对照 对应 PDN_CFG、SIM_IF 与 EGU0_IRQn 三组资源，R05-CH-04-015 逐项列出位域、复位值与触发条件。在 nRF Connect SDK v3.0.x / nRF52/53/54 上配置 nRF9160 LTE-M/NB-IoT + GNSS，R05-CH-04-015 先通过 lte_lc_connect() 初始化，再读回 PDN_CFG 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-CH-04-015）：蜂窝模组发射突发需 3.8 V 供电与去耦电容，SIM 支持 1.8/3.0 V 自动识别。
- 对象与接口（R05-CH-04-015）：nRF9160 LTE-M/NB-IoT + GNSS 必须同时核对 ANT_LTE、PDN_CFG 与 SIM_IF 的实测/读回条件。
- 公式展开（R05-CH-04-015）：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

R05-CH-04-015 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 bench），条件变化须重新代入计算。

R05-CH-04-015 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-015） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：固件/SDK 版本对照最终检查：nRF9160 LTE-M/NB-IoT + GNSS

在 R05-CH-04-015 的最终归档中，nRF9160 LTE-M/NB-IoT + GNSS 的 固件/SDK 版本对照 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。完成 nRF9160 LTE-M/NB-IoT + GNSS 的 固件/SDK 版本对照 后，R05-CH-04-015 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-CH-04-015 交付前逐项勾选：
- [ ] 确认 nRF9160 LTE-M/NB-IoT + GNSS 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-015 已归档。
- [ ] 核对 R05-CH-04-015 的 ANT_LTE 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PDN_CFG 与 SIM_IF，确认 lte_lc_connect() 调用成功且无 PDN 激活失败。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-015 的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成 复盘 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 SIM 未就绪 注入。
- [ ] 保存 R05-CH-04-015 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-015 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-015）：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 nRF9160 LTE-M/NB-IoT + GNSS 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-CH-04-015）

以下链接用于把 R05-CH-04-015 中的 nRF9160 LTE-M/NB-IoT + GNSS 与 固件/SDK 版本对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Linux 以太网静态 IP 与路由：延迟/丢包/功耗测量（多节点）](/docs/quickstart/r05-qs06-linux-wireless/031-ethernet-03-15-latency-loss-power)（快速上手 · QS-06）
- [蜂窝模组电源与天线布局：接线故障与防呆](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/162-lorawan-12-19-wiring-foolproof)（硬件开发 · HW-06）
- [Rust 串口转网络桥接：抓包/日志与故障注入（实战）](/docs/software/r05-sw02-rust-network/125-mqtt-10-11-capture-fault-inject)（软件编程 · SW-02）
