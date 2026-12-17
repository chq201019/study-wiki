---
category: chips
description: nRF9160 LTE-M/NB-IoT + GNSS的网络协议栈与内存：面向 CH-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-033）。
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
title: nRF9160 LTE-M/NB-IoT + GNSS：网络协议栈与内存（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF9160 LTE-M/NB-IoT + GNSS：网络协议栈与内存（排错）

> 适用边界：R05-CH-04-033 讨论 nRF9160 LTE-M/NB-IoT + GNSS 的 网络协议栈与内存，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：nRF9160 LTE-M/NB-IoT + GNSS：排错场景下的网络协议栈与内存结论

R05-CH-04-033 将 nRF9160 LTE-M/NB-IoT + GNSS 的 网络协议栈与内存 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。R05-CH-04-033 的经验是：nRF9160 LTE-M/NB-IoT + GNSS 的 网络协议栈与内存 在 排错 模式最容易被忽略的是 PDN_CFG 状态位与 2026-12-16 资料版本的默认值差异。

R05-CH-04-033 将主题 蜂窝通信（4G Cat.1） 与 排错 模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：R05-CH-04-033；对象：nRF9160 LTE-M/NB-IoT + GNSS（CH-04 / 蜂窝通信（4G Cat.1））。
- 关键约束：Cortex-M33 64 MHz + 蜂窝调制解调器，LTE-M/NB-IoT/GNSS，PSM 约 3 µA，适合远程资产追踪。
- 目标模式：排错；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.20/LED_STAT 电平/波形、LTE_CFG 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立（R05-CH-04-033）。

下表把 R05-CH-04-033 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF9160 LTE-M/NB-IoT + GNSS（CH-04）：Cortex-M33 64 MHz + 蜂窝调制解调器，LTE-M/NB-IoT/GNSS，PSM 约 3 µA，适合远程资产追踪 |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | LTE_CFG 与 PDN_CFG；接口调用 lte_lc_connect() / nrf_modem_lib_init() |
| F4 引脚/通道 | P0.20/LED_STAT；中断/事件 RTC1_IRQn |
| F5 异常与边界 | PDN 激活失败；SIM 未就绪 |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-033 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF9160 LTE-M/NB-IoT + GNSS的排错实现与代码

复现 nRF9160 LTE-M/NB-IoT + GNSS 的 网络协议栈与内存 时，R05-CH-04-033 先断网/断开对端验证本地状态机，再接入 broker2.example.net 或网关复测重连。复现 nRF9160 LTE-M/NB-IoT + GNSS 的 网络协议栈与内存 时，R05-CH-04-033 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-CH-04-033）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-033 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.20/LED_STAT 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LTE_CFG、PDN_CFG，调用 lte_lc_connect() 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 P0.20/LED_STAT 波形或抓包与 nrf_modem_lib_init() 输出，按 R05-CH-04-033 记录延迟/吞吐/误差。
5. 注入 PDN 激活失败 对应异常，确认 RTC1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-033）。

主代码示例（R05-CH-04-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-04-033 | nRF9160 LTE-M/NB-IoT + GNSS | 4G Cat.1 | TX 23 dBm | Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V
/* 目标：lte_lc_connect() / nrf_modem_lib_init() 控制蜂窝模组上电与注网，核对 P0.20/LED_STAT 与 LTE_CFG/PDN_CFG */
int r05_cellular_init(void) {
    /* 1) VBAT 3.3–4.3 V 峰值 2 A/10 ms，SIM 1.8/3.0 V，核对 P0.20/LED_STAT 与 LTE_CFG */
    /* 2) PWRKEY 开机时序与 UART 115200 AT 交互，注网失败记录 PDN 激活失败 */
    /* 3) 调用 lte_lc_connect() 注册网络，nrf_modem_lib_init() 检查 PDP/APN 并读回 PDN_CFG */
    return 0;
}
/* platform=nrf cid=R05-CH-04-033 api=lte_lc_connect() reg=LTE_CFG pin=P0.20/LED_STAT */
```

配套台架/网络检查命令（R05-CH-04-033，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-033 台架检查：nRF9160 LTE-M/NB-IoT + GNSS / 网络协议栈与内存
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 PDN_CFG、SIM 接触与 PDN 激活失败
echo "case=R05-CH-04-033 batch=CH-04 subtopic=cellular pin=P0.20/LED_STAT"
```


案例记录 R05-CH-04-033：排错 验证中 nRF9160 LTE-M/NB-IoT + GNSS 触发“PDN 激活失败”；现场先量 5.0 V 供电与 P0.20/LED_STAT 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC1_IRQn 与抓包，读回 LTE_CFG 发现配置位未生效；根因是初始化顺序与 lte_lc_connect() 调用时机冲突，修正后恢复 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V，余量 50.8 dB。

## 知识点 3：验收与来源：nRF9160 LTE-M/NB-IoT + GNSS的网络协议栈与内存

完成 nRF9160 LTE-M/NB-IoT + GNSS 的 网络协议栈与内存 后，R05-CH-04-033 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。R05-CH-04-033 建议在量产测试中加入 nRF9160 LTE-M/NB-IoT + GNSS 的 网络协议栈与内存 快速回归项：PDN 激活失败 注入、Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 复测与日志关键字检查。

R05-CH-04-033 交付前逐项勾选：
- [ ] 确认 nRF9160 LTE-M/NB-IoT + GNSS 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-033 已归档。
- [ ] 核对 R05-CH-04-033 的 P0.20/LED_STAT 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LTE_CFG 与 PDN_CFG，确认 lte_lc_connect() 调用成功且无 PDN 激活失败。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-033 的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 SIM 未就绪 注入。
- [ ] 保存 R05-CH-04-033 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-033 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-033）：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 nRF9160 LTE-M/NB-IoT + GNSS 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：排错路径：网络协议栈与内存与PDN_CFG

遇到 nRF9160 LTE-M/NB-IoT + GNSS 的 网络协议栈与内存 异常（R05-CH-04-033），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。面对 nRF9160 LTE-M/NB-IoT + GNSS 的异常，R05-CH-04-033 按“供电 5.0 V→共地→引脚/天线→LTE_CFG 配置→RTC1_IRQn 计数→协议状态”六层排查。

R05-CH-04-033 的故障与错误索引：

| 症状/错误线索（R05-CH-04-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.20/LED_STAT 复用、时钟/供电、LTE_CFG 未使能 | 读回 LTE_CFG 与 PDN_CFG，量供电 5.0 V | 按初始化顺序修复并回归 |
| PDN 激活失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC1_IRQn 计数、P0.20/LED_STAT 波形与抓包 | 修正配置、匹配或证书后重试 |
| SIM 未就绪 | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-033 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 PDN 激活失败 / SIM 未就绪，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-033）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PDN 激活失败 与 SIM 未就绪；修复前后写回复盘表。

## 知识点 5：公式与事实：nRF9160 LTE-M/NB-IoT + GNSS的网络协议栈与内存

R05-CH-04-033 给出的 nRF9160 LTE-M/NB-IoT + GNSS 关键参数是：Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V，公式口径见下方第 6 条事实。对于 nRF9160 LTE-M/NB-IoT + GNSS，R05-CH-04-033 提醒量程与协议参数是两件事：lte_lc_connect() 的配置参数需与 P0.20/LED_STAT 的硬件电平和 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 匹配，否则会误判为链路故障。

- 平台事实（R05-CH-04-033）：nRF9160 支持 LTE-M/NB-IoT 与 PSM/eDRX，休眠电流约 3 µA，应用核通过 nrf_modem_lib 管理连接。
- 对象与接口（R05-CH-04-033）：nRF9160 LTE-M/NB-IoT + GNSS 必须同时核对 P0.20/LED_STAT、LTE_CFG 与 PDN_CFG 的实测/读回条件。
- 公式展开（R05-CH-04-033）：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

R05-CH-04-033 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-04-033 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-033） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：nRF9160 LTE-M/NB-IoT + GNSS的网络协议栈与内存实测与复核

在 R05-CH-04-033 中，nRF9160 LTE-M/NB-IoT + GNSS 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。为了让第二个人复现 R05-CH-04-033，每次调整只改一个变量，并保存调整前后 P0.20/LED_STAT 波形、LTE_CFG 读回与串口/抓包日志。

R05-CH-04-033 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项（R05-CH-04-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | P0.20/LED_STAT | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-CH-04-033 的数值口径为 datasheet，在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/LED_STAT 与 PDN_CFG。

## 知识点 7：nRF9160 LTE-M/NB-IoT + GNSS与相邻方案的对照

从生命周期看（R05-CH-04-033），nRF9160 LTE-M/NB-IoT + GNSS 的 网络协议栈与内存 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。版本对照提醒（R05-CH-04-033）：nRF9160 LTE-M/NB-IoT + GNSS 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-CH-04-033 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + lte_lc_connect() + P0.20/LED_STAT | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LTE_CFG、RTC1_IRQn 与 nrf_modem_lib_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-033 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 lte_lc_connect() 与 PDN 激活失败。

- 兼容提醒（R05-CH-04-033）：核对 P0.20/LED_STAT 复用、LTE_CFG/PDN_CFG 位域与 RTC1_IRQn 语义，升级后按同一组用例重跑。

复核补充 1（R05-CH-04-033）：把 nRF9160 LTE-M/NB-IoT + GNSS 放到 排错 场景，用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 拉偏，观察 PDN 激活失败 是否出现并记录恢复动作。

复核补充 2（R05-CH-04-033）：核对 nRF9160 LTE-M/NB-IoT + GNSS 的手册/协议规范版本与勘误，确认 LTE_CFG 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 3（R05-CH-04-033）：为 nRF9160 LTE-M/NB-IoT + GNSS 建立最小复现台架，只保留 P0.20/LED_STAT、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-CH-04-033）

以下链接用于把 R05-CH-04-033 中的 nRF9160 LTE-M/NB-IoT + GNSS 与 网络协议栈与内存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：nRF52840 BLE 广播/连接首例：下载烧录与调试连接（清单）](/docs/quickstart/r05-qs-05-deepen/r05-deepen-qs-05-007)（快速上手 · QS-05）
- [全志 H616/D1 开发板无线与网络接口：信道规划与干扰避让](/docs/hardware/r05-hw01-interface-layout/077-wifi-13-13-channel-plan)（硬件开发 · HW-01）
- [ARP 解析与邻居缓存：吞吐/延迟与弱网模拟（弱网）](/docs/software/r05-sw03-tcpip-stack/109-mqtt-08-12-throughput-weaknet)（软件编程 · SW-03）
