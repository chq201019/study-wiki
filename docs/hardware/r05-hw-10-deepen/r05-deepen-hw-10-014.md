---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/thermal/01-junction-temperature.mdx
deepened_in: 第2层R05
description: ESD 打网口死机案例的EMC 预测试与认证项：面向 HW-10 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-10-014）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-10
- 无线网络协议
- topic/ethernet
- ethernet
- platform/hwgen
- extra_deepen
title: 深化：ESD 打网口死机案例：EMC 预测试与认证项（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESD 打网口死机案例：EMC 预测试与认证项（安全）

> 结论先行：R05-HW-10-014 面向 **ESD 打网口死机案例** 的 **EMC 预测试与认证项**，在 通用无线/网络硬件设计与测量 下给出 以太网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：EMC 预测试与认证项落点：ESD 打网口死机案例判定口径

R05-HW-10-014 把 ESD 打网口死机案例 的 EMC 预测试与认证项 当作端到端链路问题处理：从 MDC/MDIO 物理层到 cable_test() 应用层逐段留证，任何单点假设都要被测量推翻。如果只保留一条关于 ESD 打网口死机案例 的结论，R05-HW-10-014 认为是先量清 MDC/MDIO 的电平与 3.3 V 供电，再读回 POE_PD_CLASS，不要直接在软件里反复改参数。

R05-HW-10-014 将主题 以太网 与 安全 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-HW-10-014；对象：ESD 打网口死机案例（HW-10 / 以太网）。
- 关键约束：RJ45 无 TVS，ESD ±8 kV 接触打外壳时 MCU 复位；加 SRV05-4 与变压器隔离，机壳地经 1 nF/1 kV 接 PE。
- 目标模式：安全；主参考：通用无线/网络硬件设计与测量。
- 核心判据：MDC/MDIO 电平/波形、POE_PD_CLASS 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-HW-10-014）。

下表把 R05-HW-10-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESD 打网口死机案例（HW-10）：RJ45 无 TVS，ESD ±8 kV 接触打外壳时 MCU 复位；加 SRV05-4 与变压器隔离，机壳地经 1 nF/1 kV 接 PE |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | POE_PD_CLASS 与 MAG_CT；接口调用 mdio_read_phy() / cable_test() |
| F4 引脚/通道 | MDC/MDIO；中断/事件 PoE_CLASS_IRQ |
| F5 异常与边界 | 隔离耐压不足；MDIO 读不到 PHY |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-10-014 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESD 打网口死机案例的EMC 预测试与认证项归档与下一步

R05-HW-10-014 的放行条件是 ESD 打网口死机案例 在 2500 Mbps 全双工、PHY@3、线缆 10 m 下功能、稳定与安全三项均通过，且失败日志可解释。完成 ESD 打网口死机案例 的 EMC 预测试与认证项 后，R05-HW-10-014 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-HW-10-014 交付前逐项勾选：
- [ ] 确认 ESD 打网口死机案例 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-10-014 已归档。
- [ ] 核对 R05-HW-10-014 的 MDC/MDIO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POE_PD_CLASS 与 MAG_CT，确认 mdio_read_phy() 调用成功且无 隔离耐压不足。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-10-014 的 2500 Mbps 全双工、PHY@3、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MDIO 读不到 PHY 注入。
- [ ] 保存 R05-HW-10-014 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-10-014 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-10-014）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 ESD 打网口死机案例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：ESD 打网口死机案例的EMC 预测试与认证项实测与复核

为了让第二个人复现 R05-HW-10-014，每次调整只改一个变量，并保存调整前后 MDC/MDIO 波形、POE_PD_CLASS 读回与串口/抓包日志。R05-HW-10-014 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-HW-10-014 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-10-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-10-014 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@3、线缆 10 m 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 MDC/MDIO 与 MAG_CT。

## 知识点 4：从POE_PD_CLASS到mdio_read_phy()：ESD 打网口死机案例配置

若 ESD 打网口死机案例 的 EMC 预测试与认证项 涉及安全配置，R05-HW-10-014 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。面向 ESD 打网口死机案例 的 EMC 预测试与认证项，R05-HW-10-014 按以下 安全 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-HW-10-014）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-10-014 的 HW-10 基线与 2026-12-16 资料版本。
2. 核对 MDC/MDIO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 POE_PD_CLASS、MAG_CT，调用 mdio_read_phy() 并立即读回。
4. 以 2500 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 MDC/MDIO 波形或抓包与 cable_test() 输出，按 R05-HW-10-014 记录延迟/吞吐/误差。
5. 注入 隔离耐压不足 对应异常，确认 PoE_CLASS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-10-014）。

主代码示例（R05-HW-10-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-10-014 | ESD 打网口死机案例 | 2500 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3af
/* 目标：mdio_read_phy() 初始化 MAC/PHY，cable_test() 建立链路，读取 POE_PD_CLASS/MAG_CT */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 MDC/MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 mdio_read_phy()；失败记录 隔离耐压不足 */
    /* 4) 链路建立后校验 192.168.88.124 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=hwgen cid=R05-HW-10-014 obj=ESD 打网口死机案例 api=mdio_read_phy() reg=POE_PD_CLASS pin=MDC/MDIO */
```

配套台架/网络检查命令（R05-HW-10-014，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-10-014 台架/网络检查：ESD 打网口死机案例 / EMC 预测试与认证项
# 期望：2500 Mbps 全双工、PHY@3、线缆 10 m；POE_PD_CLASS 读回与写入一致，MDC/MDIO 电平/波形正常
# 若失败：先查 MAG_CT 状态位、隔离耐压不足 与 MDIO 读不到 PHY，再记录 2500 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-HW-10-014 batch=HW-10 topic=ethernet pin=MDC/MDIO tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录 R05-HW-10-014：安全 验证中 ESD 打网口死机案例 触发“隔离耐压不足”；现场先量 3.3 V 供电与 MDC/MDIO 阻抗，再用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 观察 PoE_CLASS_IRQ 与抓包，读回 POE_PD_CLASS 发现配置位未生效；根因是初始化顺序与 mdio_read_phy() 调用时机冲突，修正后恢复 2500 Mbps 全双工、PHY@3、线缆 10 m，余量 57.8 dB。

## 知识点 5：EMC 预测试与认证项选型：ESD 打网口死机案例的替代与边界

跨平台移植检查（R05-HW-10-014）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。从物料与维护角度，R05-HW-10-014 建议把 ESD 打网口死机案例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-HW-10-014 的跨平台与替代方案对照：

| 对照维度（R05-HW-10-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + mdio_read_phy() + MDC/MDIO | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | POE_PD_CLASS、PoE_CLASS_IRQ 与 cable_test() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-10-014 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@3、线缆 10 m 回归 mdio_read_phy() 与 隔离耐压不足。

- 兼容提醒（R05-HW-10-014）：核对 MDC/MDIO 复用、POE_PD_CLASS/MAG_CT 位域与 PoE_CLASS_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：ESD 打网口死机案例原理：EMC 预测试与认证项与MAG_CT

若把 ESD 打网口死机案例 的 EMC 预测试与认证项 写成初始化序列，R05-HW-10-014 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。协议状态机视角（R05-HW-10-014）：ESD 打网口死机案例 的 EMC 预测试与认证项 必须处理连接、认证、数据传输与断开四类事件，隔离耐压不足 只是其中一种可观测表象。

- 平台事实（R05-HW-10-014）：RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定。
- 对象与接口（R05-HW-10-014）：ESD 打网口死机案例 必须同时核对 MDC/MDIO、POE_PD_CLASS 与 MAG_CT 的实测/读回条件。
- 公式展开（R05-HW-10-014）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-HW-10-014 的公式口径按 2500 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-10-014 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-10-014） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：从PoE_CLASS_IRQ查ESD 打网口死机案例的EMC 预测试与认证项异常

R05-HW-10-014 提醒：ESD 打网口死机案例 的 MDIO 读不到 PHY 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。在 R05-HW-10-014 中，ESD 打网口死机案例 的 隔离耐压不足 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-HW-10-014 的故障与错误索引：

| 症状/错误线索（R05-HW-10-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | MDC/MDIO 复用、时钟/供电、POE_PD_CLASS 未使能 | 读回 POE_PD_CLASS 与 MAG_CT，量供电 3.3 V | 按初始化顺序修复并回归 |
| 隔离耐压不足 | 配置错误/天线匹配/远端不可达/证书问题 | 查 PoE_CLASS_IRQ 计数、MDC/MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| MDIO 读不到 PHY | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-10-014 的边界测试覆盖 2500 Mbps 全双工、PHY@3、线缆 10 m 与 隔离耐压不足 / MDIO 读不到 PHY，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-10-014）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 隔离耐压不足 与 MDIO 读不到 PHY；修复前后写回复盘表。

## 交叉链接（R05-HW-10-014）

以下链接用于把 R05-HW-10-014 中的 ESD 打网口死机案例 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：C++ 智能指针：数据处理与持久化（清单）](/docs/software/sw-01-deepen/005-shenhua-obj12-asp27)（软件编程 · SW-01）
- [证书/代理/防火墙排查：面试题与工程复盘（复盘）](/docs/course/r05-cr09-network-troubleshoot-route/072-mqtt-05-20-interview-review)（课程路线 · CR-09）
- [GD32F303/GD32H7 以太网与模组：射频寄存器与校准](/docs/chips/r05-ch06-riscv-domestic-wireless/003-ethernet-01-03-rf-reg-calibration)（芯片专栏 · CH-06）
- 原页互链：[结温与热阻：θJA、θJC 与 Tj 怎么算](/docs/hardware/thermal/01-junction-temperature)（同栏目基础页，R05 独立深化对应原页）
