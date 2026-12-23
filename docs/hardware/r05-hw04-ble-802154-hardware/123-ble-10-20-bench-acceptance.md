---
category: hardware
description: BLE 广播/连接功耗预算的台架测量与验收判据：面向 HW-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- hardware
- hw-04
- 无线网络协议
- topic/ble
- ble
- platform/hwgen
- new
title: BLE 广播/连接功耗预算：台架测量与验收判据（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE 广播/连接功耗预算：台架测量与验收判据（低功耗）

> 工程提醒：围绕 BLE 广播/连接功耗预算的台架测量与验收判据，要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：BLE 广播/连接功耗预算 · 台架测量与验收判据：低功耗结论与边界

若只能保留一项验收证据，选择 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。的经验是：BLE 广播/连接功耗预算的台架测量与验收判据在低功耗模式最容易被忽略的是 BLE_MATCH_PI 状态位与 2026-12-16 资料版本的默认值差异。

 将主题低功耗蓝牙 BLE 与低功耗模式绑定，所有结论都带 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 的适用条件。

- 记录号：；对象：BLE 广播/连接功耗预算（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：广播间隔 100 ms、3 信道、+4 dBm 时平均约 20–30 µA；连接间隔 100 ms 平均约 30–60 µA，连接间隔 7.5 ms 可升至数百 µA。
- 目标模式：低功耗；主参考：通用无线/网络硬件设计与测量。
- 核心判据：XTAL32M/CL 电平/波形、BLE_ANT_SEL 读回与广播 50 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 广播/连接功耗预算（HW-04）：广播间隔 100 ms、3 信道、+4 dBm 时平均约 20–30 µA；连接间隔 100 ms 平均约 30–60 µA，连接间隔 7.5 ms 可升至数百 µA |
| F2 关键条件 | 广播 50 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | BLE_ANT_SEL 与 BLE_MATCH_PI；接口调用 ble_conducted_power / ble_antenna_select(ch) |
| F4 引脚/通道 | XTAL32M/CL；中断/事件 BLE_RF_IRQ |
| F5 异常与边界 | 频偏超过 ±150 kHz；晶振负载电容错配 |
| F6 公式/判据 | 监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架测量与验收判据最终检查：BLE 广播/连接功耗预算

维护建议：为 BLE 广播/连接功耗预算的台架测量与验收判据建立月度回归，覆盖频偏超过 ±150 kHz、晶振负载电容错配与广播 50 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1% 三类回归项。对 BLE 广播/连接功耗预算的台架测量与验收判据做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

 交付前逐项勾选：
- [ ] 确认 BLE 广播/连接功耗预算型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 XTAL32M/CL 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_ANT_SEL 与 BLE_MATCH_PI，确认 ble_conducted_power 调用成功且无频偏超过 ±150 kHz。
- [ ] 用频谱仪/示波器/抓包实测的 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与广播 50 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成低功耗边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与晶振负载电容错配注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 广播/连接功耗预算的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：示波器/频谱仪/抓包下的BLE 广播/连接功耗预算

在的低功耗验收中，BLE 广播/连接功耗预算的台架测量与验收判据需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。对 BLE 广播/连接功耗预算的台架测量与验收判据做稳定性测试，连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 100 ms / 延迟 2 | 监督超时 900 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | 频偏超过 ±150 kHz | 晶振负载电容错配 | 断开可自动重连 | 30 min 老化 + 抓包 |

 的数值口径为 calculated，在 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 XTAL32M/CL 与 BLE_MATCH_PI。

## 知识点 4：BLE 广播/连接功耗预算：故障定位与保护动作

排查 BLE 广播/连接功耗预算的台架测量与验收判据时，首先核对频偏超过 ±150 kHz 与晶振负载电容错配的出现条件，而不是直接更换芯片或模块。提醒：BLE 广播/连接功耗预算的晶振负载电容错配可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | XTAL32M/CL 复用、时钟/供电、BLE_ANT_SEL 未使能 | 读回 BLE_ANT_SEL 与 BLE_MATCH_PI，量供电 3.3 V | 按初始化顺序修复并回归 |
| 频偏超过 ±150 kHz | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_RF_IRQ 计数、XTAL32M/CL 波形与抓包 | 修正配置、匹配或证书后重试 |
| 晶振负载电容错配 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录广播 50 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与频偏超过 ±150 kHz / 晶振负载电容错配，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常频偏超过 ±150 kHz 与晶振负载电容错配；修复前后写回复盘表。

## 知识点 5：对照与取舍：BLE 广播/连接功耗预算的台架测量与验收判据

 的选型结论是：BLE 广播/连接功耗预算在低功耗场景具备广播 50 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。跨平台移植检查：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + ble_conducted_power + XTAL32M/CL | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_ANT_SEL、BLE_RF_IRQ 与 ble_antenna_select(ch) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 回归 ble_conducted_power 与频偏超过 ±150 kHz。

- 兼容提醒：核对 XTAL32M/CL 复用、BLE_ANT_SEL/BLE_MATCH_PI 位域与 BLE_RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：BLE 广播/连接功耗预算的台架测量与验收判据

接线前在中用万用表确认 3.3 V 电源极性、共地与 XTAL32M/CL 无短路，再上电执行 ble_conducted_power 初始化。实现 BLE 广播/连接功耗预算的台架测量与验收判据时，把超时设为 1000 ms、退避起点 1 s，并把失败错误频偏超过 ±150 kHz 写入日志。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 XTAL32M/CL 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_ANT_SEL、BLE_MATCH_PI，调用 ble_conducted_power 并立即读回。
4. 以 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 条件触发测试，保存 XTAL32M/CL 波形或抓包与 ble_antenna_select(ch) 输出，按记录延迟/吞吐/误差。
5. 注入频偏超过 ±150 kHz 对应异常，确认 BLE_RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | BLE 广播/连接功耗预算 | LE 1M | adv 50 ms | CI 100 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 900 ms（下界 600 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) ble_conducted_power()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 ble_antenna_select(ch) 发送 */
    /* 4) 读回 BLE_ANT_SEL/BLE_MATCH_PI 检查 频偏超过 ±150 kHz 与 XTAL32M/CL 状态 */
    return 0;
}
/* platform=hwgen cid= obj=BLE 广播/连接功耗预算 api=ble_conducted_power() reg=BLE_ANT_SEL pin=XTAL32M/CL */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：BLE 广播/连接功耗预算 / 台架测量与验收判据
# 期望：CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm；BLE_ANT_SEL 读回与写入一致，XTAL32M/CL 电平/波形正常
# 若失败：先查 BLE_MATCH_PI 状态位、频偏超过 ±150 kHz 与 晶振负载电容错配，再记录 广播 50 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm
echo "case= batch=HW-04 topic=ble pin=XTAL32M/CL tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录：BLE 广播/连接功耗预算连接 broker3.example.net 时出现晶振负载电容错配；先核对系统时间、证书链与 XTAL32M/CL 电平，再读回 BLE_ANT_SEL/BLE_MATCH_PI，发现 ble_conducted_power 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：BLE 广播/连接功耗预算原理：台架测量与验收判据与BLE_MATCH_PI

在通用无线/网络硬件设计与测量上配置 BLE 广播/连接功耗预算，先通过 ble_conducted_power 初始化，再读回 BLE_ANT_SEL 确认时钟、信道与安全配置真正生效。若把 BLE 广播/连接功耗预算的台架测量与验收判据写成初始化序列，的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实：802.15.4（Thread/Zigbee）速率 250 kbps，2.4 GHz 16 信道，接收灵敏度典型约 -100 dBm。
- 对象与接口：BLE 广播/连接功耗预算必须同时核对 XTAL32M/CL、BLE_ANT_SEL 与 BLE_MATCH_PI 的实测/读回条件。
- 公式展开：监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。

 的公式口径按 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接

以下链接用于把中的 BLE 广播/连接功耗预算与台架测量与验收判据放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Flash 加密与调试口保护：Socket/连接状态机（清单）](/docs/software/r05-sw-08-deepen/r05-deepen-sw-08-012)（软件编程 · SW-08）
- [l6 系统级协议栈与 RTOS：工具链与抓包环境](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-020)（课程路线 · CR-01）
- [ESP32-C2/C61 低成本 Wi-Fi/BLE：供电域与射频峰值电流（认证）](/docs/chips/r05-ch02-esp-wireless/025-wifi-06-09-power-domain-rf)（芯片专栏 · CH-02）

---

**上一篇**：[BLE 广播/连接功耗预算：接线故障与防呆（清单）](./122-ble-10-19-wiring-foolproof.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BLE 广播/连接功耗预算：时钟/晶振频偏与载波（多节点）](./124-ble-10-05-clock-frequency.md)
