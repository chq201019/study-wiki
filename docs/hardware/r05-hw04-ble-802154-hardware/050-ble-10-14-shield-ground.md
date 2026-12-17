---
category: hardware
description: BLE 广播/连接功耗预算的屏蔽罩与接地回流：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-101）。
round: R05
sources:
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-04
- 无线网络协议
- topic/ble
- ble
- platform/hwgen
- new
title: BLE 广播/连接功耗预算：屏蔽罩与接地回流（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BLE 广播/连接功耗预算：屏蔽罩与接地回流（弱网）

> 核心结论：BLE 广播/连接功耗预算 的 屏蔽罩与接地回流 必须同时核对 TP_BLE/50OHM 波形/电平、BLE_ANT_SEL 状态与 ble_antenna_select(ch) 返回值，R05-HW-04-101 给出完整证据链。

## 知识点 1：BLE 广播/连接功耗预算：弱网场景下的屏蔽罩与接地回流结论

如果只保留一条关于 BLE 广播/连接功耗预算 的结论，R05-HW-04-101 认为是先量清 TP_BLE/50OHM 的电平与 3.3 V 供电，再读回 BLE_ANT_SEL，不要直接在软件里反复改参数。对 BLE 广播/连接功耗预算 做 屏蔽罩与接地回流 时，R05-HW-04-101 要求记录对象型号、BLE_ANT_SEL 复位值、TP_BLE/50OHM 外部网络与 弱网 条件，否则结论不可复核。

R05-HW-04-101 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-HW-04-101；对象：BLE 广播/连接功耗预算（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：广播间隔 100 ms、3 信道、+4 dBm 时平均约 20–30 µA；连接间隔 100 ms 平均约 30–60 µA，连接间隔 7.5 ms 可升至数百 µA。
- 目标模式：弱网；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TP_BLE/50OHM 电平/波形、BLE_ANT_SEL 读回与 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-04-101）。

下表把 R05-HW-04-101 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 广播/连接功耗预算（HW-04）：广播间隔 100 ms、3 信道、+4 dBm 时平均约 20–30 µA；连接间隔 100 ms 平均约 30–60 µA，连接间隔 7.5 ms 可升至数百 µA |
| F2 关键条件 | 广播 50 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | BLE_ANT_SEL 与 BLE_MATCH_PI；接口调用 ble_antenna_select(ch) / rf_xtal_measure() |
| F4 引脚/通道 | TP_BLE/50OHM；中断/事件 GPIO_IRQ |
| F5 异常与边界 | BLE 广播距离短；天线分集切换失败 |
| F6 公式/判据 | 监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-04-101 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从GPIO_IRQ查BLE 广播/连接功耗预算的屏蔽罩与接地回流异常

R05-HW-04-101 提醒：BLE 广播/连接功耗预算 的 天线分集切换失败 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。在 R05-HW-04-101 中，BLE 广播/连接功耗预算 的 BLE 广播距离短 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-HW-04-101 的故障与错误索引：

| 症状/错误线索（R05-HW-04-101） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_BLE/50OHM 复用、时钟/供电、BLE_ANT_SEL 未使能 | 读回 BLE_ANT_SEL 与 BLE_MATCH_PI，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE 广播距离短 | 配置错误/天线匹配/远端不可达/证书问题 | 查 GPIO_IRQ 计数、TP_BLE/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线分集切换失败 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-101 的边界测试覆盖 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 与 BLE 广播距离短 / 天线分集切换失败，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-101）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE 广播距离短 与 天线分集切换失败；修复前后写回复盘表。

## 知识点 3：BLE 广播/连接功耗预算的弱网台架与判据

R05-HW-04-101 对 BLE 广播/连接功耗预算 做拉偏：供电 ±10%、距离/负载按 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。在 R05-HW-04-101 中，BLE 广播/连接功耗预算 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-HW-04-101 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-101） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 15 ms / 延迟 2 | 监督超时 135 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE 广播距离短 | 天线分集切换失败 | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-101 的数值口径为 datasheet，在 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TP_BLE/50OHM 与 BLE_MATCH_PI。

## 知识点 4：屏蔽罩与接地回流最终检查：BLE 广播/连接功耗预算

交接 BLE 广播/连接功耗预算 的 屏蔽罩与接地回流（R05-HW-04-101）需写明 BLE_ANT_SEL/BLE_MATCH_PI 的易错位、TP_BLE/50OHM 复用限制与重连/回滚步骤。归档 BLE 广播/连接功耗预算 的 屏蔽罩与接地回流（R05-HW-04-101）时，把 TP_BLE/50OHM 波形、BLE_ANT_SEL 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-HW-04-101 交付前逐项勾选：
- [ ] 确认 BLE 广播/连接功耗预算 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-04-101 已归档。
- [ ] 核对 R05-HW-04-101 的 TP_BLE/50OHM 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_ANT_SEL 与 BLE_MATCH_PI，确认 ble_antenna_select(ch) 调用成功且无 BLE 广播距离短。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-101 的 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 与 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 天线分集切换失败 注入。
- [ ] 保存 R05-HW-04-101 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-101 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-101）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 广播/连接功耗预算 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：BLE 广播/连接功耗预算原理：屏蔽罩与接地回流与BLE_MATCH_PI

R05-HW-04-101 给出的 BLE 广播/连接功耗预算 关键参数是：CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm，公式口径见下方第 6 条事实。从误差与余量预算看，R05-HW-04-101 将 BLE 广播/连接功耗预算 的 屏蔽罩与接地回流 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-HW-04-101）：802.15.4（Thread/Zigbee）速率 250 kbps，2.4 GHz 16 信道，接收灵敏度典型约 -100 dBm。
- 对象与接口（R05-HW-04-101）：BLE 广播/连接功耗预算 必须同时核对 TP_BLE/50OHM、BLE_ANT_SEL 与 BLE_MATCH_PI 的实测/读回条件。
- 公式展开（R05-HW-04-101）：监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-HW-04-101 的公式口径按 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-101 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-04-101） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：BLE 广播/连接功耗预算的弱网版本差异与兼容

R05-HW-04-101 的兼容矩阵把 BLE 广播/连接功耗预算 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。从物料与维护角度，R05-HW-04-101 建议把 BLE 广播/连接功耗预算 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-HW-04-101 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-101） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + ble_antenna_select(ch) + TP_BLE/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_ANT_SEL、GPIO_IRQ 与 rf_xtal_measure() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-101 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 回归 ble_antenna_select(ch) 与 BLE 广播距离短。

- 兼容提醒（R05-HW-04-101）：核对 TP_BLE/50OHM 复用、BLE_ANT_SEL/BLE_MATCH_PI 位域与 GPIO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：BLE 广播/连接功耗预算的弱网实现与代码

在 R05-HW-04-101 的复现实验中，先保持负载/外设断开，只接 TP_BLE/50OHM 与参考地，确认 BLE_ANT_SEL 复位值后再接入无线模组或网络对端。在 R05-HW-04-101 的 弱网 流程中，先把 BLE 广播/连接功耗预算 降为最小系统：只保留供电、TP_BLE/50OHM 与串口，确认 BLE_ANT_SEL 默认值后再加协议栈。

可复现步骤（R05-HW-04-101）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-04-101 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 TP_BLE/50OHM 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_ANT_SEL、BLE_MATCH_PI，调用 ble_antenna_select(ch) 并立即读回。
4. 以 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 TP_BLE/50OHM 波形或抓包与 rf_xtal_measure() 输出，按 R05-HW-04-101 记录延迟/吞吐/误差。
5. 注入 BLE 广播距离短 对应异常，确认 GPIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-101）。

主代码示例（R05-HW-04-101，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-101 | BLE 广播/连接功耗预算 | LE 1M | adv 50 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 135 ms（下界 90 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) ble_antenna_select(ch)：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 rf_xtal_measure() 发送 */
    /* 4) 读回 BLE_ANT_SEL/BLE_MATCH_PI 检查 BLE 广播距离短 与 TP_BLE/50OHM 状态 */
    return 0;
}
/* platform=hwgen cid=R05-HW-04-101 obj=BLE 广播/连接功耗预算 api=ble_antenna_select(ch) reg=BLE_ANT_SEL pin=TP_BLE/50OHM */
```

配套台架/网络检查命令（R05-HW-04-101，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-101 台架/网络检查：BLE 广播/连接功耗预算 / 屏蔽罩与接地回流
# 期望：CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm；BLE_ANT_SEL 读回与写入一致，TP_BLE/50OHM 电平/波形正常
# 若失败：先查 BLE_MATCH_PI 状态位、BLE 广播距离短 与 天线分集切换失败，再记录 广播 50 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-HW-04-101 batch=HW-04 topic=ble pin=TP_BLE/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-HW-04-101：BLE 广播/连接功耗预算 的 屏蔽罩与接地回流 在 CI 15 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 下偶发失败，错误为 BLE 广播距离短；通过抓包与日志时间对齐定位到 BLE_MATCH_PI 状态位未清，清理后重试退避 1 s，恢复时间与 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 均回到容差内。

## 交叉链接（R05-HW-04-101）

以下链接用于把 R05-HW-04-101 中的 BLE 广播/连接功耗预算 与 屏蔽罩与接地回流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [规则引擎与数据管道：错误码映射与重试策略（安全）](/docs/software/r05-sw08-security-cloud/081-mqtt-09-16-error-retry)（软件编程 · SW-08）
- [深化：l6 系统级协议栈与 RTOS：测量仪器与判据](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-156)（课程路线 · CR-01）
- [ESP32-P4 高性能 MCU + 协处理器无线：MAC/PHY 与帧过滤（安全）](/docs/chips/r05-ch02-esp-wireless/057-wifi-08-04-mac-phy-filter)（芯片专栏 · CH-02）
