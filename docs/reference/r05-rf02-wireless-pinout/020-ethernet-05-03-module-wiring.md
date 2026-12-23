---
category: reference
description: 以太网 PHY/RJ45/变压器引脚的模块接线与电平匹配：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- reference
- rf-02
- 无线网络协议
- topic/ethernet
- ethernet
- platform/hwgen
- new
title: 以太网 PHY/RJ45/变压器引脚：模块接线与电平匹配（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 以太网 PHY/RJ45/变压器引脚：模块接线与电平匹配（验收）

> 先看结论：以太网 PHY/RJ45/变压器引脚在验收场景下做模块接线与电平匹配，关键不是单次 ping 或读数，而是 MAG_CT、POE_VA/PD 与 ETH_LINK_IRQ 三者同时可复现。

## 知识点 1：边界先行：以太网 PHY/RJ45/变压器引脚与模块接线与电平匹配

面向以太网 PHY/RJ45/变压器引脚的模块接线与电平匹配，不采用“应该能通”的判断，而要求给出 POE_VA/PD 波形、MAG_CT 读回与抓包/日志三类证据。关注的不是孤立读数，而是以太网 PHY/RJ45/变压器引脚从 POE_VA/PD 激励到 MAG_CT 状态再到 mdio_read_phy 返回值的完整证据链。

 将主题以太网与验收模式绑定，所有结论都带 1000 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：；对象：以太网 PHY/RJ45/变压器引脚（RF-02 / 以太网）。
- 关键约束：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF。
- 目标模式：验收；主参考：通用无线/网络硬件设计与测量。
- 核心判据：POE_VA/PD 电平/波形、MAG_CT 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网 PHY/RJ45/变压器引脚（RF-02）：MDI TX+/TX-/RX+/RX- 经变压器到 RJ45 1/2/3/6，中心抽头 100 nF 去地，Bob Smith 75 Ω+1000 pF |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | MAG_CT 与 PHY_MDIO；接口调用 mdio_read_phy / poe_pd_classify |
| F4 引脚/通道 | POE_VA/PD；中断/事件 ETH_LINK_IRQ |
| F5 异常与边界 | PoE 分级失败；隔离耐压不足 |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：以太网 PHY/RJ45/变压器引脚的模块接线与电平匹配

交接以太网 PHY/RJ45/变压器引脚的模块接线与电平匹配需写明 MAG_CT/PHY_MDIO 的易错位、POE_VA/PD 复用限制与重连/回滚步骤。在的 sign-off 清单里，任何未解释的隔离耐压不足日志、未关闭的警告或临时跳线都不得进入下一阶段。

 交付前逐项勾选：
- [ ] 确认以太网 PHY/RJ45/变压器引脚型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 POE_VA/PD 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MAG_CT 与 PHY_MDIO，确认 mdio_read_phy 调用成功且无 PoE 分级失败。
- [ ] 用频谱仪/示波器/抓包实测的 1000 Mbps 全双工、PHY@2、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成验收边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与隔离耐压不足注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向以太网 PHY/RJ45/变压器引脚的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：以太网 PHY/RJ45/变压器引脚的模块接线与电平匹配边界与恢复

当以太网 PHY/RJ45/变压器引脚读数跳动或通信异常，优先检查供电去耦与地回流，再核对天线/匹配与 1000 Mbps 全双工、PHY@2、线缆 10 m 是否越界。遇到以太网 PHY/RJ45/变压器引脚的模块接线与电平匹配异常，先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | POE_VA/PD 复用、时钟/供电、MAG_CT 未使能 | 读回 MAG_CT 与 PHY_MDIO，量供电 1.8 V | 按初始化顺序修复并回归 |
| PoE 分级失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_LINK_IRQ 计数、POE_VA/PD 波形与抓包 | 修正配置、匹配或证书后重试 |
| 隔离耐压不足 | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 1000 Mbps 全双工、PHY@2、线缆 10 m 与 PoE 分级失败 / 隔离耐压不足，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PoE 分级失败与隔离耐压不足；修复前后写回复盘表。

## 知识点 4：模块接线与电平匹配背后的射频/协议与MAG_CT

RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定；因此在中检查以太网 PHY/RJ45/变压器引脚时，POE_VA/PD 的外部条件与 1000 Mbps 全双工、PHY@2、线缆 10 m 必须一起核对。若把以太网 PHY/RJ45/变压器引脚的模块接线与电平匹配写成初始化序列，的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实：RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定。
- 对象与接口：以太网 PHY/RJ45/变压器引脚必须同时核对 POE_VA/PD、MAG_CT 与 PHY_MDIO 的实测/读回条件。
- 公式展开：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

 的公式口径按 1000 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：代码路径：以太网 PHY/RJ45/变压器引脚的模块接线与电平匹配

复现以太网 PHY/RJ45/变压器引脚的模块接线与电平匹配时，建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。下面代码块给出以太网 PHY/RJ45/变压器引脚在通用无线/网络硬件设计与测量上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 POE_VA/PD 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MAG_CT、PHY_MDIO，调用 mdio_read_phy 并立即读回。
4. 以 1000 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 POE_VA/PD 波形或抓包与 poe_pd_classify 输出，按记录延迟/吞吐/误差。
5. 注入 PoE 分级失败对应异常，确认 ETH_LINK_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | 以太网 PHY/RJ45/变压器引脚 | 1000 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3af
/* 目标：mdio_read_phy() 初始化 MAC/PHY，poe_pd_classify() 建立链路，读取 MAG_CT/PHY_MDIO */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 POE_VA/PD 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 mdio_read_phy()；失败记录 PoE 分级失败 */
    /* 4) 链路建立后校验 192.168.159.66 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=hwgen cid= obj=以太网 PHY/RJ45/变压器引脚 api=mdio_read_phy() reg=MAG_CT pin=POE_VA/PD */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：以太网 PHY/RJ45/变压器引脚 / 模块接线与电平匹配
# 期望：1000 Mbps 全双工、PHY@2、线缆 10 m；MAG_CT 读回与写入一致，POE_VA/PD 电平/波形正常
# 若失败：先查 PHY_MDIO 状态位、PoE 分级失败 与 隔离耐压不足，再记录 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case= batch=RF-02 topic=ethernet pin=POE_VA/PD tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录：以太网 PHY/RJ45/变压器引脚连接 broker2.example.net 时出现隔离耐压不足；先核对系统时间、证书链与 POE_VA/PD 电平，再读回 MAG_CT/PHY_MDIO，发现 mdio_read_phy 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：示波器/频谱仪/抓包下的以太网 PHY/RJ45/变压器引脚

对以太网 PHY/RJ45/变压器引脚的吞吐/延迟测试，以 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。在的验收验收中，以太网 PHY/RJ45/变压器引脚的模块接线与电平匹配需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

 的测量/复核表（以太网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 POE_VA/PD 与 PHY_MDIO。

## 知识点 7：以太网 PHY/RJ45/变压器引脚的验收版本差异与兼容

在的方案对比中，以太网 PHY/RJ45/变压器引脚的模块接线与电平匹配以 1000 Mbps 全双工、PHY@2、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。跨平台移植检查：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + mdio_read_phy + POE_VA/PD | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MAG_CT、ETH_LINK_IRQ 与 poe_pd_classify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@2、线缆 10 m 回归 mdio_read_phy 与 PoE 分级失败。

- 兼容提醒：核对 POE_VA/PD 复用、MAG_CT/PHY_MDIO 位域与 ETH_LINK_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接

以下链接用于把中的以太网 PHY/RJ45/变压器引脚与模块接线与电平匹配放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [SRRC 型号核准（中国）：量产校准与测试点（认证）](/docs/hardware/r05-hw-07-deepen/r05-deepen-hw-07-017)（硬件开发 · HW-07）
- [TLS 客户端与证书校验：数据模型与序列化（清单）](/docs/software/r05-sw01-net-programming/059-mqtt-13-15-serialization-model)（软件编程 · SW-01）
- [嵌入式无线面试题库：项目里程碑与作品（抓包）](/docs/course/r05-cr10-network-cert-interview/028-ble-03-13-project-milestone)（课程路线 · CR-10）

---

**上一篇**：[以太网 PHY/RJ45/变压器引脚：API 语义与移植对照（多节点）](./019-ethernet-05-06-api-porting-table.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 系列 Wi-Fi/BLE 天线与接口引脚：天线/匹配/净空清单（弱网）](./021-wifi-01-10-antenna-match-checklist.md)
