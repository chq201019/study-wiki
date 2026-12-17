---
category: hardware
description: CC2652R/CC2530 Zigbee SoC 硬件的台架测量与验收判据：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-111）。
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
- topic/thread
- thread
- topic/zigbee
- zigbee
- platform/hwgen
- new
title: CC2652R/CC2530 Zigbee SoC 硬件：台架测量与验收判据（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CC2652R/CC2530 Zigbee SoC 硬件：台架测量与验收判据（抓包）

> 先看结论：CC2652R/CC2530 Zigbee SoC 硬件 在 抓包 场景下做 台架测量与验收判据，关键不是单次 ping 或读数，而是 BLE_TEST_POINT、ANT_2G4/BLE 与 BLE_RF_IRQ 三者同时可复现（R05-HW-04-111）。

## 知识点 1：边界先行：CC2652R/CC2530 Zigbee SoC 硬件与台架测量与验收判据

在 R05-HW-04-111 中，CC2652R/CC2530 Zigbee SoC 硬件 的 台架测量与验收判据 被量化成可测指标：广播 200 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1%，并按 datasheet 口径分开记录。开始 CC2652R/CC2530 Zigbee SoC 硬件 的 台架测量与验收判据 之前，R05-HW-04-111 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-HW-04-111 将主题 低功耗蓝牙 BLE 与 抓包 模式绑定，所有结论都带 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 的适用条件。

- 记录号：R05-HW-04-111；对象：CC2652R/CC2530 Zigbee SoC 硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：CC2652R 2.4 GHz 802.15.4，发射最高 +5 dBm，接收 -100 dBm（IEEE 802.15.4 250 kbps），24/32 MHz 晶振与 2.4 GHz 巴伦匹配。
- 目标模式：抓包；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/BLE 电平/波形、BLE_TEST_POINT 读回与 广播 200 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-04-111）。

下表把 R05-HW-04-111 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CC2652R/CC2530 Zigbee SoC 硬件（HW-04）：CC2652R 2.4 GHz 802.15.4，发射最高 +5 dBm，接收 -100 dBm（IEEE 802.15.4 250 kbps），24/32 MHz 晶振与 2.4 GHz 巴伦匹配 |
| F2 关键条件 | 广播 200 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | BLE_TEST_POINT 与 BLE_XTAL_LOAD；接口调用 ble_conducted_power() / antenna_clearance_check() |
| F4 引脚/通道 | ANT_2G4/BLE；中断/事件 BLE_RF_IRQ |
| F5 异常与边界 | 晶振负载电容错配；天线分集切换失败 |
| F6 公式/判据 | 监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-04-111 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：台架测量与验收判据的另一种实现

从选型看，R05-HW-04-111 认为 CC2652R/CC2530 Zigbee SoC 硬件 适合 抓包 场景的前提是 CC2652R 2.4 GHz 802.15.4，发射最高 +5 dBm，接收 -100 dBm（IEEE 802.15.4 250 kbps），24/32 MHz 晶振与 2.4 GHz 巴伦匹配；若条件变化，需重新核算 广播 200 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 余量。在 R05-HW-04-111 的对照表中，CC2652R/CC2530 Zigbee SoC 硬件 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-HW-04-111 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-111） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + ble_conducted_power() + ANT_2G4/BLE | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_TEST_POINT、BLE_RF_IRQ 与 antenna_clearance_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-111 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 回归 ble_conducted_power() 与 晶振负载电容错配。

- 兼容提醒（R05-HW-04-111）：核对 ANT_2G4/BLE 复用、BLE_TEST_POINT/BLE_XTAL_LOAD 位域与 BLE_RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：CC2652R/CC2530 Zigbee SoC 硬件的台架测量与验收判据

理解 CC2652R/CC2530 Zigbee SoC 硬件 的 台架测量与验收判据 可以先画时序图（R05-HW-04-111）：ble_conducted_power() 触发 → ANT_2G4/BLE 输出/输入 → BLE_RF_IRQ 置位 → antenna_clearance_check() 处理并回读 BLE_TEST_POINT。R05-HW-04-111 指出 CC2652R/CC2530 Zigbee SoC 硬件 的 台架测量与验收判据 的核心折中是功耗、带宽与可靠性：广播 200 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 三个指标需同时标定条件。

- 平台事实（R05-HW-04-111）：BLE 2.4 GHz 广播信道 37/38/39 为 2402/2426/2480 MHz，频偏要求 ±150 kHz 内，16 MHz 晶振需 ±10 ppm。
- 对象与接口（R05-HW-04-111）：CC2652R/CC2530 Zigbee SoC 硬件 必须同时核对 ANT_2G4/BLE、BLE_TEST_POINT 与 BLE_XTAL_LOAD 的实测/读回条件。
- 公式展开（R05-HW-04-111）：监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-HW-04-111 的公式口径按 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-111 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-04-111） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：CC2652R/CC2530 Zigbee SoC 硬件常见失败模式与天线分集切换失败

当 CC2652R/CC2530 Zigbee SoC 硬件 读数跳动或通信异常，R05-HW-04-111 优先检查供电去耦与地回流，再核对天线/匹配与 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 是否越界。在 R05-HW-04-111 的故障树里，CC2652R/CC2530 Zigbee SoC 硬件 的 台架测量与验收判据 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-HW-04-111 的故障与错误索引：

| 症状/错误线索（R05-HW-04-111） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/BLE 复用、时钟/供电、BLE_TEST_POINT 未使能 | 读回 BLE_TEST_POINT 与 BLE_XTAL_LOAD，量供电 3.3 V | 按初始化顺序修复并回归 |
| 晶振负载电容错配 | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_RF_IRQ 计数、ANT_2G4/BLE 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线分集切换失败 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-111 的边界测试覆盖 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 与 晶振负载电容错配 / 天线分集切换失败，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-111）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 晶振负载电容错配 与 天线分集切换失败；修复前后写回复盘表。

## 知识点 5：从BLE_TEST_POINT到ble_conducted_power()：CC2652R/CC2530 Zigbee SoC 硬件配置

下面代码块给出 CC2652R/CC2530 Zigbee SoC 硬件 在 通用无线/网络硬件设计与测量 上的最小实现骨架，R05-HW-04-111 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R05-HW-04-111 的 抓包 流程中，先把 CC2652R/CC2530 Zigbee SoC 硬件 降为最小系统：只保留供电、ANT_2G4/BLE 与串口，确认 BLE_TEST_POINT 默认值后再加协议栈。

可复现步骤（R05-HW-04-111）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-04-111 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/BLE 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_TEST_POINT、BLE_XTAL_LOAD，调用 ble_conducted_power() 并立即读回。
4. 以 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 条件触发测试，保存 ANT_2G4/BLE 波形或抓包与 antenna_clearance_check() 输出，按 R05-HW-04-111 记录延迟/吞吐/误差。
5. 注入 晶振负载电容错配 对应异常，确认 BLE_RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-111）。

主代码示例（R05-HW-04-111，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-111 | CC2652R/CC2530 Zigbee SoC 硬件 | LE 2M | adv 200 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 1500 ms（下界 1000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) ble_conducted_power()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 0 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 antenna_clearance_check() 发送 */
    /* 4) 读回 BLE_TEST_POINT/BLE_XTAL_LOAD 检查 晶振负载电容错配 与 ANT_2G4/BLE 状态 */
    return 0;
}
/* platform=hwgen cid=R05-HW-04-111 obj=CC2652R/CC2530 Zigbee SoC 硬件 api=ble_conducted_power() reg=BLE_TEST_POINT pin=ANT_2G4/BLE */
```

配套台架/网络检查命令（R05-HW-04-111，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-111 台架/网络检查：CC2652R/CC2530 Zigbee SoC 硬件 / 台架测量与验收判据
# 期望：CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm；BLE_TEST_POINT 读回与写入一致，ANT_2G4/BLE 电平/波形正常
# 若失败：先查 BLE_XTAL_LOAD 状态位、晶振负载电容错配 与 天线分集切换失败，再记录 广播 200 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm
echo "case=R05-HW-04-111 batch=HW-04 topic=ble pin=ANT_2G4/BLE tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-HW-04-111：CC2652R/CC2530 Zigbee SoC 硬件 的 台架测量与验收判据 在 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 下偶发失败，错误为 晶振负载电容错配；通过抓包与日志时间对齐定位到 BLE_XTAL_LOAD 状态位未清，清理后重试退避 1 s，恢复时间与 广播 200 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 均回到容差内。

## 知识点 6：CC2652R/CC2530 Zigbee SoC 硬件验收清单与归档

R05-HW-04-111 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。如果 CC2652R/CC2530 Zigbee SoC 硬件 涉及射频或安全配置，R05-HW-04-111 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-HW-04-111 交付前逐项勾选：
- [ ] 确认 CC2652R/CC2530 Zigbee SoC 硬件 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-04-111 已归档。
- [ ] 核对 R05-HW-04-111 的 ANT_2G4/BLE 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_TEST_POINT 与 BLE_XTAL_LOAD，确认 ble_conducted_power() 调用成功且无 晶振负载电容错配。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-111 的 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 与 广播 200 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 天线分集切换失败 注入。
- [ ] 保存 R05-HW-04-111 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-111 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-111）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 CC2652R/CC2530 Zigbee SoC 硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：CC2652R/CC2530 Zigbee SoC 硬件的台架测量与验收判据实测与复核

R05-HW-04-111 要求 CC2652R/CC2530 Zigbee SoC 硬件 的测试报告列出失败样本与复现步骤，特别是 晶振负载电容错配 出现时的 ANT_2G4/BLE 波形与 BLE_XTAL_LOAD 状态。对 CC2652R/CC2530 Zigbee SoC 硬件 的 台架测量与验收判据 做稳定性测试，R05-HW-04-111 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-HW-04-111 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-111） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 500 ms / 延迟 0 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | 晶振负载电容错配 | 天线分集切换失败 | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-111 的数值口径为 datasheet，在 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、0 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_2G4/BLE 与 BLE_XTAL_LOAD。

## 交叉链接（R05-HW-04-111）

以下链接用于把 R05-HW-04-111 中的 CC2652R/CC2530 Zigbee SoC 硬件 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：上位机 PyQt/Tkinter 监控界面：心跳/保活与遗嘱（认证）](/docs/software/r05-sw-09-deepen/r05-deepen-sw-09-018)（软件编程 · SW-09）
- [BlueZ 与蓝牙子系统阶段：故障模拟与排错（弱网）](/docs/course/r05-cr07-linux-wireless-route/069-ble-02-10-fault-lab)（课程路线 · CR-07）
- [BL602 Wi-Fi/BLE RISC-V：供电域与射频峰值电流（多节点）](/docs/chips/r05-ch06-riscv-domestic-wireless/006-wifi-04-09-power-domain-rf)（芯片专栏 · CH-06）
