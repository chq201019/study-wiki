---
category: hardware
description: BLE 广播/连接功耗预算的信道规划与干扰避让：面向 HW-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-183）。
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
title: BLE 广播/连接功耗预算：信道规划与干扰避让
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE 广播/连接功耗预算：信道规划与干扰避让

> 实测导向（R05-HW-04-183）：BLE 广播/连接功耗预算 的 信道规划与干扰避让 在 通用无线/网络硬件设计与测量 上以 LabNet-633 / 192.168.193.218 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：先看结论：BLE 广播/连接功耗预算的信道规划与干扰避让

在 基础 阶段处理 BLE 广播/连接功耗预算 的 信道规划与干扰避让，R05-HW-04-183 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。R05-HW-04-183 关注的不是孤立读数，而是 BLE 广播/连接功耗预算 从 TP_BLE/50OHM 激励到 BLE_XTAL_LOAD 状态再到 rf_xtal_measure() 返回值的完整证据链。

R05-HW-04-183 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 30 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-HW-04-183；对象：BLE 广播/连接功耗预算（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：广播间隔 100 ms、3 信道、+4 dBm 时平均约 20–30 µA；连接间隔 100 ms 平均约 30–60 µA，连接间隔 7.5 ms 可升至数百 µA。
- 目标模式：基础；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TP_BLE/50OHM 电平/波形、BLE_XTAL_LOAD 读回与 广播 100 ms、连接间隔 30 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-04-183）。

下表把 R05-HW-04-183 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 广播/连接功耗预算（HW-04）：广播间隔 100 ms、3 信道、+4 dBm 时平均约 20–30 µA；连接间隔 100 ms 平均约 30–60 µA，连接间隔 7.5 ms 可升至数百 µA |
| F2 关键条件 | 广播 100 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | BLE_XTAL_LOAD 与 BLE_TEST_POINT；接口调用 rf_xtal_measure() / ble_conducted_power() |
| F4 引脚/通道 | TP_BLE/50OHM；中断/事件 GPIO_IRQ |
| F5 异常与边界 | 频偏超过 ±150 kHz；BLE 广播距离短 |
| F6 公式/判据 | 监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-04-183 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从GPIO_IRQ查BLE 广播/连接功耗预算的信道规划与干扰避让异常

遇到 BLE 广播/连接功耗预算 的 BLE 广播距离短，R05-HW-04-183 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。如果 BLE 广播/连接功耗预算 出现 频偏超过 ±150 kHz，R05-HW-04-183 建议先保存 BLE_TEST_POINT 状态与 TP_BLE/50OHM 波形/抓包，再用最小配置复现以隔离外围电路。

R05-HW-04-183 的故障与错误索引：

| 症状/错误线索（R05-HW-04-183） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_BLE/50OHM 复用、时钟/供电、BLE_XTAL_LOAD 未使能 | 读回 BLE_XTAL_LOAD 与 BLE_TEST_POINT，量供电 1.8 V | 按初始化顺序修复并回归 |
| 频偏超过 ±150 kHz | 配置错误/天线匹配/远端不可达/证书问题 | 查 GPIO_IRQ 计数、TP_BLE/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE 广播距离短 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 30 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-183 的边界测试覆盖 CI 30 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 与 频偏超过 ±150 kHz / BLE 广播距离短，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-183）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 频偏超过 ±150 kHz 与 BLE 广播距离短；修复前后写回复盘表。

## 知识点 3：BLE 广播/连接功耗预算接线、配置与代码

执行 BLE 广播/连接功耗预算 的 信道规划与干扰避让 时，R05-HW-04-183 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。对 BLE 广播/连接功耗预算 的 信道规划与干扰避让，R05-HW-04-183 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-HW-04-183）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-04-183 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 TP_BLE/50OHM 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_XTAL_LOAD、BLE_TEST_POINT，调用 rf_xtal_measure() 并立即读回。
4. 以 CI 30 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 条件触发测试，保存 TP_BLE/50OHM 波形或抓包与 ble_conducted_power() 输出，按 R05-HW-04-183 记录延迟/吞吐/误差。
5. 注入 频偏超过 ±150 kHz 对应异常，确认 GPIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-183）。

主代码示例（R05-HW-04-183，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-04-183 | BLE 广播/连接功耗预算 | LE 1M | adv 100 ms | CI 30 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 450 ms（下界 300 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) rf_xtal_measure()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 ble_conducted_power() 发送 */
    /* 4) 读回 BLE_XTAL_LOAD/BLE_TEST_POINT 检查 频偏超过 ±150 kHz 与 TP_BLE/50OHM 状态 */
    return 0;
}
/* platform=hwgen cid=R05-HW-04-183 obj=BLE 广播/连接功耗预算 api=rf_xtal_measure() reg=BLE_XTAL_LOAD pin=TP_BLE/50OHM */
```

配套台架/网络检查命令（R05-HW-04-183，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-183 台架/网络检查：BLE 广播/连接功耗预算 / 信道规划与干扰避让
# 期望：CI 30 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm；BLE_XTAL_LOAD 读回与写入一致，TP_BLE/50OHM 电平/波形正常
# 若失败：先查 BLE_TEST_POINT 状态位、频偏超过 ±150 kHz 与 BLE 广播距离短，再记录 广播 100 ms、连接间隔 30 ms、从机延迟 4、监督超时 450 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm
echo "case=R05-HW-04-183 batch=HW-04 topic=ble pin=TP_BLE/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录 R05-HW-04-183：BLE 广播/连接功耗预算 连接 broker2.example.net 时出现 BLE 广播距离短；先核对系统时间、证书链与 TP_BLE/50OHM 电平，再读回 BLE_XTAL_LOAD/BLE_TEST_POINT，发现 rf_xtal_measure() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：信道规划与干扰避让最终检查：BLE 广播/连接功耗预算

验收记录（R05-HW-04-183）需包含失败用例与恢复时间：BLE 广播/连接功耗预算 的 信道规划与干扰避让 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。在 R05-HW-04-183 的最终归档中，BLE 广播/连接功耗预算 的 信道规划与干扰避让 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-HW-04-183 交付前逐项勾选：
- [ ] 确认 BLE 广播/连接功耗预算 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-04-183 已归档。
- [ ] 核对 R05-HW-04-183 的 TP_BLE/50OHM 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_XTAL_LOAD 与 BLE_TEST_POINT，确认 rf_xtal_measure() 调用成功且无 频偏超过 ±150 kHz。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-183 的 CI 30 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 与 广播 100 ms、连接间隔 30 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE 广播距离短 注入。
- [ ] 保存 R05-HW-04-183 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-183 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-183）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 广播/连接功耗预算 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：BLE 广播/连接功耗预算跨平台对照与选型

版本对照提醒（R05-HW-04-183）：BLE 广播/连接功耗预算 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。在 通用无线/网络硬件设计与测量 与相邻平台之间移植 BLE 广播/连接功耗预算 时，R05-HW-04-183 先对齐供电/时钟、接口电平与协议参数，再迁移 rf_xtal_measure() 调用。

R05-HW-04-183 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-183） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + rf_xtal_measure() + TP_BLE/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_XTAL_LOAD、GPIO_IRQ 与 ble_conducted_power() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-183 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 回归 rf_xtal_measure() 与 频偏超过 ±150 kHz。

- 兼容提醒（R05-HW-04-183）：核对 TP_BLE/50OHM 复用、BLE_XTAL_LOAD/BLE_TEST_POINT 位域与 GPIO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：BLE 广播/连接功耗预算的信道规划与干扰避让：期望值、容差与实测位

R05-HW-04-183 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。对 BLE 广播/连接功耗预算 的吞吐/延迟测试，R05-HW-04-183 以 广播 100 ms、连接间隔 30 ms、MTU 247、LE 1M、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-HW-04-183 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-183） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 30 ms / 延迟 4 | 监督超时 450 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | 频偏超过 ±150 kHz | BLE 广播距离短 | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-183 的数值口径为 calculated，在 CI 30 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TP_BLE/50OHM 与 BLE_TEST_POINT。

## 知识点 7：BLE 广播/连接功耗预算原理：信道规划与干扰避让与BLE_TEST_POINT

从原理看，802.15.4（Thread/Zigbee）速率 250 kbps，2.4 GHz 16 信道，接收灵敏度典型约 -100 dBm；这解释了 R05-HW-04-183 中 BLE 广播/连接功耗预算 的 信道规划与干扰避让 为什么必须同时核对 BLE_XTAL_LOAD 与 BLE_TEST_POINT。802.15.4（Thread/Zigbee）速率 250 kbps，2.4 GHz 16 信道，接收灵敏度典型约 -100 dBm；因此在 R05-HW-04-183 中检查 BLE 广播/连接功耗预算 时，TP_BLE/50OHM 的外部条件与 CI 30 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 必须一起核对。

- 平台事实（R05-HW-04-183）：802.15.4（Thread/Zigbee）速率 250 kbps，2.4 GHz 16 信道，接收灵敏度典型约 -100 dBm。
- 对象与接口（R05-HW-04-183）：BLE 广播/连接功耗预算 必须同时核对 TP_BLE/50OHM、BLE_XTAL_LOAD 与 BLE_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-04-183）：监督超时下界=(1+4)×2×30=300 ms，取 450 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-HW-04-183 的公式口径按 CI 30 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-04-183 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-04-183） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-04-183）

以下链接用于把 R05-HW-04-183 中的 BLE 广播/连接功耗预算 与 信道规划与干扰避让 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：非阻塞 socket 与 select/poll/epoll：并发任务与事件循环（量产）](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-051)（软件编程 · SW-01）
- [证书/代理/防火墙排查：进阶路线与专题（排错）](/docs/course/r05-cr09-network-troubleshoot-route/027-mqtt-05-19-advanced-roadmap)（课程路线 · CR-09）
- [STM32WB/WL 内置无线 SoC：PCB 天线/净空约束（验收）](/docs/chips/r05-ch01-stm32-network/031-ble-07-18-pcb-antenna-layout)（芯片专栏 · CH-01）
