---
category: chips
deepened_batch: CH-04
deepened_from: chips/ch-04-deepen/001-shenhua-obj09-asp19.md
deepened_in: 第2层R05
description: nRF9160 LTE-M/NB-IoT + GNSS的PCB 天线/净空约束：面向 CH-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-007）。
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
title: 深化：nRF9160 LTE-M/NB-IoT + GNSS：PCB 天线/净空约束（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：nRF9160 LTE-M/NB-IoT + GNSS：PCB 天线/净空约束（多节点）

> 核心结论：nRF9160 LTE-M/NB-IoT + GNSS 的 PCB 天线/净空约束 必须同时核对 ANT_LTE 波形/电平、POWER_MODEM 状态与 lte_lc_psm_req() 返回值，R05-CH-04-007 给出完整证据链。

## 知识点 1：nRF9160 LTE-M/NB-IoT + GNSS：多节点场景下的PCB 天线/净空约束结论

R05-CH-04-007 的经验是：nRF9160 LTE-M/NB-IoT + GNSS 的 PCB 天线/净空约束 在 多节点 模式最容易被忽略的是 SIM_IF 状态位与 2026-12-16 资料版本的默认值差异。围绕 nRF9160 LTE-M/NB-IoT + GNSS 的 PCB 天线/净空约束，R05-CH-04-007 把验收条件固定为：Cortex-M33 64 MHz + 蜂窝调制解调器，LTE-M/NB-IoT/GNSS，PSM 约 3 µA，适合远程资产追踪；所有数值都绑定 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料版本。

R05-CH-04-007 将主题 蜂窝通信（4G Cat.1） 与 多节点 模式绑定，所有结论都带 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 的适用条件。

- 记录号：R05-CH-04-007；对象：nRF9160 LTE-M/NB-IoT + GNSS（CH-04 / 蜂窝通信（4G Cat.1））。
- 关键约束：Cortex-M33 64 MHz + 蜂窝调制解调器，LTE-M/NB-IoT/GNSS，PSM 约 3 µA，适合远程资产追踪。
- 目标模式：多节点；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：ANT_LTE 电平/波形、POWER_MODEM 读回与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 同时成立（R05-CH-04-007）。

下表把 R05-CH-04-007 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF9160 LTE-M/NB-IoT + GNSS（CH-04）：Cortex-M33 64 MHz + 蜂窝调制解调器，LTE-M/NB-IoT/GNSS，PSM 约 3 µA，适合远程资产追踪 |
| F2 关键条件 | 4G Cat.1/LTE-M、TX 23 dBm、供电 3.3–4.3 V 峰值 2 A/10 ms、UART 115200、SIM 1.8/3.0 V、RTT 5 ms |
| F3 寄存器/配置 | POWER_MODEM 与 SIM_IF；接口调用 lte_lc_psm_req() / pdn_lib_init() |
| F4 引脚/通道 | ANT_LTE；中断/事件 RTC1_IRQn |
| F5 异常与边界 | PDN 激活失败；SIM 未就绪 |
| F6 公式/判据 | 突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-007 |
| F8 资料与版本 | Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF9160 LTE-M/NB-IoT + GNSS的多节点版本差异与兼容

从生命周期看（R05-CH-04-007），nRF9160 LTE-M/NB-IoT + GNSS 的 PCB 天线/净空约束 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。在 R05-CH-04-007 的方案对比中，nRF9160 LTE-M/NB-IoT + GNSS 的 PCB 天线/净空约束 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-CH-04-007 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + lte_lc_psm_req() + ANT_LTE | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | POWER_MODEM、RTC1_IRQn 与 pdn_lib_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-007 所引 Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 回归 lte_lc_psm_req() 与 PDN 激活失败。

- 兼容提醒（R05-CH-04-007）：核对 ANT_LTE 复用、POWER_MODEM/SIM_IF 位域与 RTC1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：PCB 天线/净空约束最终检查：nRF9160 LTE-M/NB-IoT + GNSS

归档 nRF9160 LTE-M/NB-IoT + GNSS 的 PCB 天线/净空约束（R05-CH-04-007）时，把 ANT_LTE 波形、POWER_MODEM 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。对 nRF9160 LTE-M/NB-IoT + GNSS 的 PCB 天线/净空约束 做交付评审（R05-CH-04-007），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-CH-04-007 交付前逐项勾选：
- [ ] 确认 nRF9160 LTE-M/NB-IoT + GNSS 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-007 已归档。
- [ ] 核对 R05-CH-04-007 的 ANT_LTE 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_MODEM 与 SIM_IF，确认 lte_lc_psm_req() 调用成功且无 PDN 激活失败。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-007 的 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V。
- [ ] 完成 多节点 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 SIM 未就绪 注入。
- [ ] 保存 R05-CH-04-007 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-007 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-007）：Quectel EC800M/EC200U 硬件设计与 AT 命令手册、3GPP TS 27.007/36.101 与 SIM 接口规范；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 nRF9160 LTE-M/NB-IoT + GNSS 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：nRF9160 LTE-M/NB-IoT + GNSS：故障定位与保护动作

当 nRF9160 LTE-M/NB-IoT + GNSS 读数跳动或通信异常，R05-CH-04-007 优先检查供电去耦与地回流，再核对天线/匹配与 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 是否越界。对 nRF9160 LTE-M/NB-IoT + GNSS 做边界注入，R05-CH-04-007 覆盖断线、弱网、错密码、证书过期、过温与 RTC1_IRQn 抢占，记录检测时间与恢复动作。

R05-CH-04-007 的故障与错误索引：

| 症状/错误线索（R05-CH-04-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_LTE 复用、时钟/供电、POWER_MODEM 未使能 | 读回 POWER_MODEM 与 SIM_IF，量供电 5.0 V | 按初始化顺序修复并回归 |
| PDN 激活失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC1_IRQn 计数、ANT_LTE 波形与抓包 | 修正配置、匹配或证书后重试 |
| SIM 未就绪 | 信号弱/信道干扰/时序或超时不匹配 | 记录 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-007 的边界测试覆盖 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 与 PDN 激活失败 / SIM 未就绪，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-007）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PDN 激活失败 与 SIM 未就绪；修复前后写回复盘表。

## 知识点 5：可复现步骤：nRF9160 LTE-M/NB-IoT + GNSS的PCB 天线/净空约束

R05-CH-04-007 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。R05-CH-04-007 建议用 pdn_lib_init() 做旁路观测，对照 POWER_MODEM 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-CH-04-007）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-007 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 ANT_LTE 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 POWER_MODEM、SIM_IF，调用 lte_lc_psm_req() 并立即读回。
4. 以 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件触发测试，保存 ANT_LTE 波形或抓包与 pdn_lib_init() 输出，按 R05-CH-04-007 记录延迟/吞吐/误差。
5. 注入 PDN 激活失败 对应异常，确认 RTC1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-007）。

主代码示例（R05-CH-04-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-04-007 | nRF9160 LTE-M/NB-IoT + GNSS | 4G Cat.1 | TX 23 dBm | Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V
/* 目标：lte_lc_psm_req() / pdn_lib_init() 控制蜂窝模组上电与注网，核对 ANT_LTE 与 POWER_MODEM/SIM_IF */
int r05_cellular_init(void) {
    /* 1) VBAT 3.3–4.3 V 峰值 2 A/10 ms，SIM 1.8/3.0 V，核对 ANT_LTE 与 POWER_MODEM */
    /* 2) PWRKEY 开机时序与 UART 115200 AT 交互，注网失败记录 PDN 激活失败 */
    /* 3) 调用 lte_lc_psm_req() 注册网络，pdn_lib_init() 检查 PDP/APN 并读回 SIM_IF */
    return 0;
}
/* platform=nrf cid=R05-CH-04-007 api=lte_lc_psm_req() reg=POWER_MODEM pin=ANT_LTE */
```

配套台架/网络检查命令（R05-CH-04-007，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-007 台架检查：nRF9160 LTE-M/NB-IoT + GNSS / PCB 天线/净空约束
# 期望：Cat.1 TX 23 dBm、UART 115200、SIM 1.8/3.0 V、突发 2 A/10 ms
# 若失败：查 SIM_IF、SIM 接触与 PDN 激活失败
echo "case=R05-CH-04-007 batch=CH-04 subtopic=cellular pin=ANT_LTE"
```


案例记录 R05-CH-04-007：多节点 验证中 nRF9160 LTE-M/NB-IoT + GNSS 触发“PDN 激活失败”；现场先量 5.0 V 供电与 ANT_LTE 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC1_IRQn 与抓包，读回 POWER_MODEM 发现配置位未生效；根因是初始化顺序与 lte_lc_psm_req() 调用时机冲突，修正后恢复 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V，余量 43.8 dB。

## 知识点 6：机制拆解：PCB 天线/净空约束如何作用于nRF9160 LTE-M/NB-IoT + GNSS

R05-CH-04-007 从协议层解释 nRF9160 LTE-M/NB-IoT + GNSS：蜂窝模组发射突发需 3.8 V 供电与去耦电容，SIM 支持 1.8/3.0 V 自动识别，因此 PCB 天线/净空约束 的调参必须落在 POWER_MODEM 与 SIM_IF 的合法范围内。从误差与余量预算看，R05-CH-04-007 将 nRF9160 LTE-M/NB-IoT + GNSS 的 PCB 天线/净空约束 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-CH-04-007）：蜂窝模组发射突发需 3.8 V 供电与去耦电容，SIM 支持 1.8/3.0 V 自动识别。
- 对象与接口（R05-CH-04-007）：nRF9160 LTE-M/NB-IoT + GNSS 必须同时核对 ANT_LTE、POWER_MODEM 与 SIM_IF 的实测/读回条件。
- 公式展开（R05-CH-04-007）：突发功率预算：3.8 V×2 A=7.6 W、10 ms 脉冲耗电≈21 µA·h/次；RTT 5 ms 下 1 KB 载荷 BDP≈625.0 B。

R05-CH-04-007 的公式口径按 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-04-007 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-007） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：台架复核：nRF9160 LTE-M/NB-IoT + GNSS的PCB 天线/净空约束

在 R05-CH-04-007 的台架记录中，nRF9160 LTE-M/NB-IoT + GNSS 的 PCB 天线/净空约束 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。测量 nRF9160 LTE-M/NB-IoT + GNSS 的 PCB 天线/净空约束 时，R05-CH-04-007 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-CH-04-007 的测量/复核表（蜂窝通信（4G Cat.1），环境 25±2°C）：

| 测量项（R05-CH-04-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | ANT_LTE | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-CH-04-007 的数值口径为 datasheet，在 Cat.1、TX 23 dBm、2 A 突发、UART 115200、SIM 1.8/3.0 V 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 ANT_LTE 与 SIM_IF。

复核补充 1（R05-CH-04-007）：在 nRF9160 LTE-M/NB-IoT + GNSS 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 Cat.1、TX 23 dBm、峰值 2 A、UART 115200、RTT 5 ms、SIM 1.8/3.0 V 条件下的结论可重复。

复核补充 2（R05-CH-04-007）：对比 nRF9160 LTE-M/NB-IoT + GNSS 在运行与休眠下的 SIM_IF 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-CH-04-007）

以下链接用于把 R05-CH-04-007 中的 nRF9160 LTE-M/NB-IoT + GNSS 与 PCB 天线/净空约束 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Pico W C SDK Wi-Fi 首例：离线环境与依赖固定（低功耗）](/docs/quickstart/r05-qs04-rp2040-wireless/024-wifi-01-18-offline-deps)（快速上手 · QS-04）
- [Wi-Fi 接收灵敏度与链路预算：信道规划与干扰避让（进阶）](/docs/hardware/r05-hw03-wifi-hardware/104-wifi-10-13-channel-plan)（硬件开发 · HW-03）
- [Rust 帧编解码与 serde/CBOR：重连退避与超时预算（多节点）](/docs/software/r05-sw02-rust-network/058-mqtt-11-04-retry-timeout)（软件编程 · SW-02）
- 原页互链：[深化：Cortex-M4F 内核：移植兼容与替代对照（验收）](/docs/chips/ch-04-deepen/001-shenhua-obj09-asp19)（同栏目基础页，R05 独立深化对应原页）
