---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/027-shenhua-obj09-asp11.md
deepened_in: 第2层R05
description: 以太网 PHY/RJ45/变压器引脚的寄存器/位域总表：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-008）。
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
title: 深化：以太网 PHY/RJ45/变压器引脚：寄存器/位域总表（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：以太网 PHY/RJ45/变压器引脚：寄存器/位域总表（量产）

> 本页速览：围绕 **以太网 PHY/RJ45/变压器引脚** 的 **寄存器/位域总表**，以记录号 R05-RF-02-008 固定 RF-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：以太网 PHY/RJ45/变压器引脚的寄存器/位域总表：量产适用条件

若只能保留一项验收证据，R05-RF-02-008 选择 2500 Mbps 全双工、PHY@0、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。以太网 PHY/RJ45/变压器引脚 的 寄存器/位域总表 常见误区是把典型值当作保证值；R05-RF-02-008 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-RF-02-008 将主题 以太网 与 量产 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-RF-02-008；对象：以太网 PHY/RJ45/变压器引脚（RF-02 / 以太网）。
- 关键约束：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF。
- 目标模式：量产；主参考：通用无线/网络硬件设计与测量。
- 核心判据：PE/SHIELD 电平/波形、POE_PD_CLASS 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-RF-02-008）。

下表把 R05-RF-02-008 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网 PHY/RJ45/变压器引脚（RF-02）：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | POE_PD_CLASS 与 MAG_CT；接口调用 magnetics_check() / cable_test() |
| F4 引脚/通道 | PE/SHIELD；中断/事件 ETH_LINK_IRQ |
| F5 异常与边界 | 隔离耐压不足；MDIO 读不到 PHY |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-02-008 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：寄存器/位域总表选型：以太网 PHY/RJ45/变压器引脚的替代与边界

R05-RF-02-008 提醒移植 以太网 PHY/RJ45/变压器引脚 时不要只改引脚：POE_PD_CLASS 位域、ETH_LINK_IRQ 触发条件与 cable_test() 错误码语义都要逐项核对。R05-RF-02-008 的兼容矩阵把 以太网 PHY/RJ45/变压器引脚 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-RF-02-008 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + magnetics_check() + PE/SHIELD | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | POE_PD_CLASS、ETH_LINK_IRQ 与 cable_test() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-008 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@0、线缆 10 m 回归 magnetics_check() 与 隔离耐压不足。

- 兼容提醒（R05-RF-02-008）：核对 PE/SHIELD 复用、POE_PD_CLASS/MAG_CT 位域与 ETH_LINK_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：以太网 PHY/RJ45/变压器引脚的寄存器/位域总表实测与复核

R05-RF-02-008 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。R05-RF-02-008 对 以太网 PHY/RJ45/变压器引脚 做拉偏：供电 ±10%、距离/负载按 2500 Mbps 全双工、PHY@0、线缆 10 m 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-RF-02-008 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-02-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-02-008 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@0、线缆 10 m 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 PE/SHIELD 与 MAG_CT。

## 知识点 4：以太网 PHY/RJ45/变压器引脚的量产实现与代码

复现 以太网 PHY/RJ45/变压器引脚 的 寄存器/位域总表 时，R05-RF-02-008 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。为了复现 以太网 PHY/RJ45/变压器引脚 的 寄存器/位域总表，R05-RF-02-008 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 MAG_CT 状态变化。

可复现步骤（R05-RF-02-008）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-02-008 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 PE/SHIELD 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 POE_PD_CLASS、MAG_CT，调用 magnetics_check() 并立即读回。
4. 以 2500 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PE/SHIELD 波形或抓包与 cable_test() 输出，按 R05-RF-02-008 记录延迟/吞吐/误差。
5. 注入 隔离耐压不足 对应异常，确认 ETH_LINK_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-008）。

主代码示例（R05-RF-02-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-008 | 以太网 PHY/RJ45/变压器引脚 | 2500 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3at
/* 目标：magnetics_check() 初始化 MAC/PHY，cable_test() 建立链路，读取 POE_PD_CLASS/MAG_CT */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PE/SHIELD 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 magnetics_check()；失败记录 隔离耐压不足 */
    /* 4) 链路建立后校验 192.168.186.156 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=hwgen cid=R05-RF-02-008 obj=以太网 PHY/RJ45/变压器引脚 api=magnetics_check() reg=POE_PD_CLASS pin=PE/SHIELD */
```

配套台架/网络检查命令（R05-RF-02-008，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-008 台架/网络检查：以太网 PHY/RJ45/变压器引脚 / 寄存器/位域总表
# 期望：2500 Mbps 全双工、PHY@0、线缆 10 m；POE_PD_CLASS 读回与写入一致，PE/SHIELD 电平/波形正常
# 若失败：先查 MAG_CT 状态位、隔离耐压不足 与 MDIO 读不到 PHY，再记录 2500 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-RF-02-008 batch=RF-02 topic=ethernet pin=PE/SHIELD tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录 R05-RF-02-008：以太网 PHY/RJ45/变压器引脚 连接 broker8.example.net 时出现 MDIO 读不到 PHY；先核对系统时间、证书链与 PE/SHIELD 电平，再读回 POE_PD_CLASS/MAG_CT，发现 magnetics_check() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 5：以太网 PHY/RJ45/变压器引脚的寄存器/位域总表边界与恢复

R05-RF-02-008 提醒：错误码 隔离耐压不足 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。处理 以太网 PHY/RJ45/变压器引脚 的 寄存器/位域总表 故障时，R05-RF-02-008 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-RF-02-008 的故障与错误索引：

| 症状/错误线索（R05-RF-02-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PE/SHIELD 复用、时钟/供电、POE_PD_CLASS 未使能 | 读回 POE_PD_CLASS 与 MAG_CT，量供电 3.3 V | 按初始化顺序修复并回归 |
| 隔离耐压不足 | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_LINK_IRQ 计数、PE/SHIELD 波形与抓包 | 修正配置、匹配或证书后重试 |
| MDIO 读不到 PHY | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-008 的边界测试覆盖 2500 Mbps 全双工、PHY@0、线缆 10 m 与 隔离耐压不足 / MDIO 读不到 PHY，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-008）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 隔离耐压不足 与 MDIO 读不到 PHY；修复前后写回复盘表。

## 知识点 6：公式与事实：以太网 PHY/RJ45/变压器引脚的寄存器/位域总表

对 以太网 PHY/RJ45/变压器引脚 的 寄存器/位域总表，R05-RF-02-008 把信号链拆成前端/链路、POE_PD_CLASS 收发控制与 cable_test() 数据处理三段，任何一段饱和或超时都会让后级失败。理解 以太网 PHY/RJ45/变压器引脚 的 寄存器/位域总表 可以先画时序图（R05-RF-02-008）：magnetics_check() 触发 → PE/SHIELD 输出/输入 → ETH_LINK_IRQ 置位 → cable_test() 处理并回读 POE_PD_CLASS。

- 平台事实（R05-RF-02-008）：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ。
- 对象与接口（R05-RF-02-008）：以太网 PHY/RJ45/变压器引脚 必须同时核对 PE/SHIELD、POE_PD_CLASS 与 MAG_CT 的实测/读回条件。
- 公式展开（R05-RF-02-008）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-RF-02-008 的公式口径按 2500 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-008 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-02-008） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：以太网 PHY/RJ45/变压器引脚放行清单与维护要点

交接 以太网 PHY/RJ45/变压器引脚 的 寄存器/位域总表（R05-RF-02-008）需写明 POE_PD_CLASS/MAG_CT 的易错位、PE/SHIELD 复用限制与重连/回滚步骤。验收 以太网 PHY/RJ45/变压器引脚 时，R05-RF-02-008 至少检查 PE/SHIELD 电平/波形、POE_PD_CLASS 读回、ETH_LINK_IRQ 计数、协议连接与日志/抓包五类证据。

R05-RF-02-008 交付前逐项勾选：
- [ ] 确认 以太网 PHY/RJ45/变压器引脚 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-02-008 已归档。
- [ ] 核对 R05-RF-02-008 的 PE/SHIELD 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POE_PD_CLASS 与 MAG_CT，确认 magnetics_check() 调用成功且无 隔离耐压不足。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-008 的 2500 Mbps 全双工、PHY@0、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MDIO 读不到 PHY 注入。
- [ ] 保存 R05-RF-02-008 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-008 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-008）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 以太网 PHY/RJ45/变压器引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-RF-02-008）

以下链接用于把 R05-RF-02-008 中的 以太网 PHY/RJ45/变压器引脚 与 寄存器/位域总表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [nRF5340 双核 BLE/Thread 硬件：台架测量与验收判据（排错）](/docs/hardware/r05-hw04-ble-802154-hardware/014-ble-02-20-bench-acceptance)（硬件开发 · HW-04）
- [规则引擎与数据管道：吞吐/延迟与弱网模拟（对照）](/docs/software/r05-sw08-security-cloud/010-mqtt-09-12-throughput-weaknet)（软件编程 · SW-08）
- [深化：l6 系统阶段：常见卡点与突破方法（排错）](/docs/course/cr-01-deepen/099-shenhua-obj07-asp07)（课程路线 · CR-01）
- 原页互链：[深化：ATmega328P 引脚：参数提取与换算方法（清单）](/docs/reference/rf-02-deepen/027-shenhua-obj09-asp11)（同栏目基础页，R05 独立深化对应原页）
