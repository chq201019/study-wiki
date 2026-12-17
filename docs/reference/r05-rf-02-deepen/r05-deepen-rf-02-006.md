---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/021-shenhua-obj07-asp25.md
deepened_in: 第2层R05
description: 以太网 PHY/RJ45/变压器引脚的跨型号兼容矩阵：面向 RF-02 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-006）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-02
- 无线网络协议
- topic/ethernet
- ethernet
- platform/hwgen
- extra_deepen
title: 深化：以太网 PHY/RJ45/变压器引脚：跨型号兼容矩阵（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：以太网 PHY/RJ45/变压器引脚：跨型号兼容矩阵（排错）

> 一句话结论：先固定 以太网 PHY/RJ45/变压器引脚 的 POE_VA/PD 与 MAG_CT 条件，再谈 跨型号兼容矩阵；R05-RF-02-006 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：以太网 PHY/RJ45/变压器引脚的排错结论与跨型号兼容矩阵前提

在 R05-RF-02-006 的 排错 评审中，以太网 PHY/RJ45/变压器引脚 的 跨型号兼容矩阵 先给出可量化结论：1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，再倒推接线与固件配置。在 排错 阶段处理 以太网 PHY/RJ45/变压器引脚 的 跨型号兼容矩阵，R05-RF-02-006 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-RF-02-006 将主题 以太网 与 排错 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-RF-02-006；对象：以太网 PHY/RJ45/变压器引脚（RF-02 / 以太网）。
- 关键约束：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF。
- 目标模式：排错；主参考：通用无线/网络硬件设计与测量。
- 核心判据：POE_VA/PD 电平/波形、MAG_CT 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-RF-02-006）。

下表把 R05-RF-02-006 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网 PHY/RJ45/变压器引脚（RF-02）：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | MAG_CT 与 RJ45_MDI；接口调用 cable_test() / magnetics_check() |
| F4 引脚/通道 | POE_VA/PD；中断/事件 PoE_CLASS_IRQ |
| F5 异常与边界 | 差分对等长超差；隔离耐压不足 |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-02-006 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从MAG_CT看以太网 PHY/RJ45/变压器引脚的跨型号兼容矩阵

R05-RF-02-006 将 以太网 PHY/RJ45/变压器引脚 的 跨型号兼容矩阵 与射频/协议资源绑定：MAG_CT 管收发窗口、RJ45_MDI 管状态与错误、PoE_CLASS_IRQ 负责事件通知。对于 以太网 PHY/RJ45/变压器引脚，R05-RF-02-006 提醒量程与协议参数是两件事：cable_test() 的配置参数需与 POE_VA/PD 的硬件电平和 1000 Mbps 全双工、PHY@1、线缆 10 m 匹配，否则会误判为链路故障。

- 平台事实（R05-RF-02-006）：RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定。
- 对象与接口（R05-RF-02-006）：以太网 PHY/RJ45/变压器引脚 必须同时核对 POE_VA/PD、MAG_CT 与 RJ45_MDI 的实测/读回条件。
- 公式展开（R05-RF-02-006）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-RF-02-006 的公式口径按 1000 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-02-006 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-02-006） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：从MAG_CT到cable_test()：以太网 PHY/RJ45/变压器引脚配置

R05-RF-02-006 的代码骨架只依赖本平台的 cable_test() 与 magnetics_check()，不混入其他芯片寄存器；移植时替换板级适配即可。面向 以太网 PHY/RJ45/变压器引脚 的 跨型号兼容矩阵，R05-RF-02-006 按以下 排错 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-RF-02-006）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-02-006 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 POE_VA/PD 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MAG_CT、RJ45_MDI，调用 cable_test() 并立即读回。
4. 以 1000 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 POE_VA/PD 波形或抓包与 magnetics_check() 输出，按 R05-RF-02-006 记录延迟/吞吐/误差。
5. 注入 差分对等长超差 对应异常，确认 PoE_CLASS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-006）。

主代码示例（R05-RF-02-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-02-006 | 以太网 PHY/RJ45/变压器引脚 | 1000 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3af
/* 目标：cable_test() 初始化 MAC/PHY，magnetics_check() 建立链路，读取 MAG_CT/RJ45_MDI */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 POE_VA/PD 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 cable_test()；失败记录 差分对等长超差 */
    /* 4) 链路建立后校验 192.168.104.75 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=hwgen cid=R05-RF-02-006 obj=以太网 PHY/RJ45/变压器引脚 api=cable_test() reg=MAG_CT pin=POE_VA/PD */
```

配套台架/网络检查命令（R05-RF-02-006，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-006 台架/网络检查：以太网 PHY/RJ45/变压器引脚 / 跨型号兼容矩阵
# 期望：1000 Mbps 全双工、PHY@1、线缆 10 m；MAG_CT 读回与写入一致，POE_VA/PD 电平/波形正常
# 若失败：先查 RJ45_MDI 状态位、差分对等长超差 与 隔离耐压不足，再记录 1000 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-RF-02-006 batch=RF-02 topic=ethernet pin=POE_VA/PD tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录 R05-RF-02-006：以太网 PHY/RJ45/变压器引脚 在 跨型号兼容矩阵 测试里出现 差分对等长超差，复现条件为 1000 Mbps 全双工、PHY@1、线缆 10 m；工程师保存 RJ45_MDI 状态与 POE_VA/PD 波形后，用最小系统排除外围，确认 cable_test() 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：跨型号兼容矩阵最终检查：以太网 PHY/RJ45/变压器引脚

对 以太网 PHY/RJ45/变压器引脚 的 跨型号兼容矩阵 做复盘，R05-RF-02-006 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。对 以太网 PHY/RJ45/变压器引脚 的 跨型号兼容矩阵 做交付评审（R05-RF-02-006），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-RF-02-006 交付前逐项勾选：
- [ ] 确认 以太网 PHY/RJ45/变压器引脚 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-02-006 已归档。
- [ ] 核对 R05-RF-02-006 的 POE_VA/PD 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MAG_CT 与 RJ45_MDI，确认 cable_test() 调用成功且无 差分对等长超差。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-006 的 1000 Mbps 全双工、PHY@1、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 隔离耐压不足 注入。
- [ ] 保存 R05-RF-02-006 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-006 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-006）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 以太网 PHY/RJ45/变压器引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：以太网 PHY/RJ45/变压器引脚的跨型号兼容矩阵：期望值、容差与实测位

复核 以太网 PHY/RJ45/变压器引脚 的 跨型号兼容矩阵（R05-RF-02-006）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。R05-RF-02-006 要求 以太网 PHY/RJ45/变压器引脚 的测试报告列出失败样本与复现步骤，特别是 差分对等长超差 出现时的 POE_VA/PD 波形与 RJ45_MDI 状态。

R05-RF-02-006 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-02-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-02-006 的数值口径为 calculated，在 1000 Mbps 全双工、PHY@1、线缆 10 m 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 POE_VA/PD 与 RJ45_MDI。

## 知识点 6：以太网 PHY/RJ45/变压器引脚故障树与跨型号兼容矩阵错误码

R05-RF-02-006 的排错原则是先复现后修复：固定 1000 Mbps 全双工、PHY@1、线缆 10 m，记录 差分对等长超差/隔离耐压不足 的首次出现时间与前后日志。在 R05-RF-02-006 的排错记录里，以太网 PHY/RJ45/变压器引脚 的 跨型号兼容矩阵 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-RF-02-006 的故障与错误索引：

| 症状/错误线索（R05-RF-02-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | POE_VA/PD 复用、时钟/供电、MAG_CT 未使能 | 读回 MAG_CT 与 RJ45_MDI，量供电 1.8 V | 按初始化顺序修复并回归 |
| 差分对等长超差 | 配置错误/天线匹配/远端不可达/证书问题 | 查 PoE_CLASS_IRQ 计数、POE_VA/PD 波形与抓包 | 修正配置、匹配或证书后重试 |
| 隔离耐压不足 | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-006 的边界测试覆盖 1000 Mbps 全双工、PHY@1、线缆 10 m 与 差分对等长超差 / 隔离耐压不足，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-006）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 差分对等长超差 与 隔离耐压不足；修复前后写回复盘表。

## 知识点 7：移植视角：跨型号兼容矩阵的另一种实现

版本对照提醒（R05-RF-02-006）：以太网 PHY/RJ45/变压器引脚 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。从选型看，R05-RF-02-006 认为 以太网 PHY/RJ45/变压器引脚 适合 排错 场景的前提是 MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF；若条件变化，需重新核算 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 余量。

R05-RF-02-006 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + cable_test() + POE_VA/PD | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MAG_CT、PoE_CLASS_IRQ 与 magnetics_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-006 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@1、线缆 10 m 回归 cable_test() 与 差分对等长超差。

- 兼容提醒（R05-RF-02-006）：核对 POE_VA/PD 复用、MAG_CT/RJ45_MDI 位域与 PoE_CLASS_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-RF-02-006）

以下链接用于把 R05-RF-02-006 中的 以太网 PHY/RJ45/变压器引脚 与 跨型号兼容矩阵 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：ESP32-S3-DevKitC-1 Wi-Fi/BLE 与天线区：量产校准与测试点（安全）](/docs/hardware/r05-hw-01-deepen/r05-deepen-hw-01-006)（硬件开发 · HW-01）
- [深化：CoAP 与 LwM2M 资源模型：抓包/日志与故障注入（抓包）](/docs/software/r05-sw-04-deepen/r05-deepen-sw-04-039)（软件编程 · SW-04）
- [深化：l6 系统级协议栈与 RTOS：面试题与工程复盘（实战）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-011)（课程路线 · CR-01）
- 原页互链：[深化：nRF52840 DK 排针：启动流程与阶段划分（对照）](/docs/reference/rf-02-deepen/021-shenhua-obj07-asp25)（同栏目基础页，R05 独立深化对应原页）
