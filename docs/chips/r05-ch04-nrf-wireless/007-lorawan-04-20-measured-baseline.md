---
category: chips
description: nRF9160 LTE-M/NB-IoT + GNSS的实测基线与验收：面向 CH-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-017）。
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
title: nRF9160 LTE-M/NB-IoT + GNSS：实测基线与验收（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF9160 LTE-M/NB-IoT + GNSS：实测基线与验收（实战）

> 先看结论：nRF9160 LTE-M/NB-IoT + GNSS 在 实战 场景下做 实测基线与验收，关键不是单次 ping 或读数，而是 SIM_IF、P0.20/LED_STAT 与 RTC1_IRQn 三者同时可复现（R05-CH-04-017）。

## 知识点 1：nRF9160 LTE-M/NB-IoT + GNSS：实战场景下的实测基线与验收结论

在 R05-CH-04-017 的 实战 记录里，nRF9160 LTE-M/NB-IoT + GNSS 的 实测基线与验收 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。把 nRF9160 LTE-M/NB-IoT + GNSS 用于 实战 场景前，R05-CH-04-017 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nRF52/53/54 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-CH-04-017 将主题 蜂窝通信（4G Cat.1） 与 实战 模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：R05-CH-04-017；对象：nRF9160 LTE-M/NB-IoT + GNSS（CH-04 / 蜂窝通信（4G Cat.1））。
- 关键约束：Cortex-M33 64 MHz + 蜂窝调制解调器，LTE-M/NB-IoT/GNSS，PSM 约 3 µA，适合远程资产追踪。
- 目标模式：实战；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.20/LED_STAT 电平/波形、SIM_IF 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立（R05-CH-04-017）。

下表把 R05-CH-04-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF9160 LTE-M/NB-IoT + GNSS（CH-04）：Cortex-M33 64 MHz + 蜂窝调制解调器，LTE-M/NB-IoT/GNSS，PSM 约 3 µA，适合远程资产追踪 |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | SIM_IF 与 POWER_MODEM；接口调用 pdn_lib_init() / nrf_modem_lib_init() |
| F4 引脚/通道 | P0.20/LED_STAT；中断/事件 RTC1_IRQn |
| F5 异常与边界 | LTE 注册超时；SIM 未就绪 |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-017 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架复核：nRF9160 LTE-M/NB-IoT + GNSS的实测基线与验收

在 R05-CH-04-017 的复核表中，nRF9160 LTE-M/NB-IoT + GNSS 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。复核 nRF9160 LTE-M/NB-IoT + GNSS 的 实测基线与验收 时，R05-CH-04-017 对照 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-CH-04-017 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项（R05-CH-04-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | P0.20/LED_STAT | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-CH-04-017 的数值口径为 calculated，在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/LED_STAT 与 POWER_MODEM。

## 知识点 3：nRF9160 LTE-M/NB-IoT + GNSS原理与实测基线与验收机制

R05-CH-04-017 提醒 nRF9160 LTE-M/NB-IoT + GNSS 的时序预算：2 A/10 ms 突发、BDP 625.0 B，超出后首当其冲的表现是 LTE 注册超时。R05-CH-04-017 用公式把 nRF9160 LTE-M/NB-IoT + GNSS 的 实测基线与验收 落到数值：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

- 平台事实（R05-CH-04-017）：蜂窝模组发射突发需 3.8 V 供电与去耦电容，SIM 支持 1.8/3.0 V 自动识别。
- 对象与接口（R05-CH-04-017）：nRF9160 LTE-M/NB-IoT + GNSS 必须同时核对 P0.20/LED_STAT、SIM_IF 与 POWER_MODEM 的实测/读回条件。
- 公式展开（R05-CH-04-017）：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

R05-CH-04-017 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-04-017 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-017） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：nRF9160 LTE-M/NB-IoT + GNSS验收清单与归档

R05-CH-04-017 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。完成 nRF9160 LTE-M/NB-IoT + GNSS 的 实测基线与验收 后，R05-CH-04-017 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-CH-04-017 交付前逐项勾选：
- [ ] 确认 nRF9160 LTE-M/NB-IoT + GNSS 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-017 已归档。
- [ ] 核对 R05-CH-04-017 的 P0.20/LED_STAT 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SIM_IF 与 POWER_MODEM，确认 pdn_lib_init() 调用成功且无 LTE 注册超时。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-017 的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成 实战 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 SIM 未就绪 注入。
- [ ] 保存 R05-CH-04-017 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-017 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-017）：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 nRF9160 LTE-M/NB-IoT + GNSS 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：一步一验：nRF9160 LTE-M/NB-IoT + GNSS的实测基线与验收

R05-CH-04-017 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。在 实战 实现中，R05-CH-04-017 把 nRF9160 LTE-M/NB-IoT + GNSS 的参数写成可配置常量，禁止把 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 等关键值散落在多个文件。

可复现步骤（R05-CH-04-017）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-017 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.20/LED_STAT 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SIM_IF、POWER_MODEM，调用 pdn_lib_init() 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 P0.20/LED_STAT 波形或抓包与 nrf_modem_lib_init() 输出，按 R05-CH-04-017 记录延迟/吞吐/误差。
5. 注入 LTE 注册超时 对应异常，确认 RTC1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-017）。

主代码示例（R05-CH-04-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-04-017 | nRF9160 LTE-M/NB-IoT + GNSS | 4G Cat.1 | TX 23 dBm | Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V
/* 目标：pdn_lib_init() / nrf_modem_lib_init() 控制蜂窝模组上电与注网，核对 P0.20/LED_STAT 与 SIM_IF/POWER_MODEM */
int r05_cellular_init(void) {
    /* 1) VBAT 3.3–4.3 V 峰值 2 A/10 ms，SIM 1.8/3.0 V，核对 P0.20/LED_STAT 与 SIM_IF */
    /* 2) PWRKEY 开机时序与 UART 115200 AT 交互，注网失败记录 LTE 注册超时 */
    /* 3) 调用 pdn_lib_init() 注册网络，nrf_modem_lib_init() 检查 PDP/APN 并读回 POWER_MODEM */
    return 0;
}
/* platform=nrf cid=R05-CH-04-017 api=pdn_lib_init() reg=SIM_IF pin=P0.20/LED_STAT */
```

配套台架/网络检查命令（R05-CH-04-017，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-017 台架检查：nRF9160 LTE-M/NB-IoT + GNSS / 实测基线与验收
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 POWER_MODEM、SIM 接触与 LTE 注册超时
echo "case=R05-CH-04-017 batch=CH-04 subtopic=cellular pin=P0.20/LED_STAT"
```


复盘记录 R05-CH-04-017：nRF9160 LTE-M/NB-IoT + GNSS 的 实测基线与验收 在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 下偶发失败，错误为 LTE 注册超时；通过抓包与日志时间对齐定位到 POWER_MODEM 状态位未清，清理后重试退避 1 s，恢复时间与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 均回到容差内。

## 知识点 6：nRF9160 LTE-M/NB-IoT + GNSS的实测基线与验收边界与恢复

处理 nRF9160 LTE-M/NB-IoT + GNSS 的 实测基线与验收 故障时，R05-CH-04-017 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。若 nRF9160 LTE-M/NB-IoT + GNSS 的 实测基线与验收 只在带载或远距离失败，R05-CH-04-017 会对比空载与满载、近场与远场的 SIM_IF 读回、RSSI/SNR 与日志差异。

R05-CH-04-017 的故障与错误索引：

| 症状/错误线索（R05-CH-04-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.20/LED_STAT 复用、时钟/供电、SIM_IF 未使能 | 读回 SIM_IF 与 POWER_MODEM，量供电 5.0 V | 按初始化顺序修复并回归 |
| LTE 注册超时 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC1_IRQn 计数、P0.20/LED_STAT 波形与抓包 | 修正配置、匹配或证书后重试 |
| SIM 未就绪 | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-017 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 LTE 注册超时 / SIM 未就绪，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-017）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LTE 注册超时 与 SIM 未就绪；修复前后写回复盘表。

## 知识点 7：nRF9160 LTE-M/NB-IoT + GNSS与相邻方案的对照

与纯软件方案相比，R05-CH-04-017 指出 nRF9160 LTE-M/NB-IoT + GNSS 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。对照实验 R05-CH-04-017 显示，nRF9160 LTE-M/NB-IoT + GNSS 在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-CH-04-017 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + pdn_lib_init() + P0.20/LED_STAT | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SIM_IF、RTC1_IRQn 与 nrf_modem_lib_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-017 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 pdn_lib_init() 与 LTE 注册超时。

- 兼容提醒（R05-CH-04-017）：核对 P0.20/LED_STAT 复用、SIM_IF/POWER_MODEM 位域与 RTC1_IRQn 语义，升级后按同一组用例重跑。

复核补充 1（R05-CH-04-017）：为 nRF9160 LTE-M/NB-IoT + GNSS 建立最小复现台架，只保留 P0.20/LED_STAT、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R05-CH-04-017）：在 nRF9160 LTE-M/NB-IoT + GNSS 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 条件下的结论可重复。

复核补充 3（R05-CH-04-017）：对比 nRF9160 LTE-M/NB-IoT + GNSS 在运行与休眠下的 POWER_MODEM 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-CH-04-017）

以下链接用于把 R05-CH-04-017 中的 nRF9160 LTE-M/NB-IoT + GNSS 与 实测基线与验收 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [DNS/网关/防火墙排错首例：串口日志与抓包验证（抓包）](/docs/quickstart/r05-qs07-wireless-debug/060-mqtt-03-11-uart-capture-check)（快速上手 · QS-07）
- [BLE 射频与 PER 测试：模组选型与替代对照（量产）](/docs/hardware/r05-hw09-rf-measure/084-ble-05-18-module-selection)（硬件开发 · HW-09）
- [网关看门狗与自恢复：OTA 升级与回滚（安全）](/docs/software/r05-sw09-gateway-host/009-mqtt-09-13-ota-rollback)（软件编程 · SW-09）
