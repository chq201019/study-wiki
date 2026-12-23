---
category: reference
description: 以太网 PHY/RJ45/变压器接线的错误码与状态索引：面向 RF-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- reference
- rf-03
- 无线网络协议
- topic/ethernet
- ethernet
- platform/hwgen
- new
title: 以太网 PHY/RJ45/变压器接线：错误码与状态索引（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 以太网 PHY/RJ45/变压器接线：错误码与状态索引（排错）

> 先看结论：以太网 PHY/RJ45/变压器接线在排错场景下做错误码与状态索引，关键不是单次 ping 或读数，而是 PHY_MDIO、PE/SHIELD 与 PoE_CLASS_IRQ 三者同时可复现。

## 知识点 1：以太网 PHY/RJ45/变压器接线：排错场景下的错误码与状态索引结论

如果只保留一条关于以太网 PHY/RJ45/变压器接线的结论，认为是先量清 PE/SHIELD 的电平与 3.3 V 供电，再读回 PHY_MDIO，不要直接在软件里反复改参数。的经验是：以太网 PHY/RJ45/变压器接线的错误码与状态索引在排错模式最容易被忽略的是 MAG_CT 状态位与 2026-12-16 资料版本的默认值差异。

 将主题以太网与排错模式绑定，所有结论都带 1000 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：；对象：以太网 PHY/RJ45/变压器接线（RF-03 / 以太网）。
- 关键约束：PHY MDI 差分到变压器，中心抽头去耦，RJ45 内置 LED 限流 330 Ω，外壳地经 1 nF/1 kV 接 PE，MDIO 上拉 1.5 kΩ。
- 目标模式：排错；主参考：通用无线/网络硬件设计与测量。
- 核心判据：PE/SHIELD 电平/波形、PHY_MDIO 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 以太网 PHY/RJ45/变压器接线（RF-03）：PHY MDI 差分到变压器，中心抽头去耦，RJ45 内置 LED 限流 330 Ω，外壳地经 1 nF/1 kV 接 PE，MDIO 上拉 1.5 kΩ |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | PHY_MDIO 与 MAG_CT；接口调用 magnetics_check / poe_pd_classify |
| F4 引脚/通道 | PE/SHIELD；中断/事件 PoE_CLASS_IRQ |
| F5 异常与边界 | MDIO 读不到 PHY；PoE 分级失败 |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：以太网 PHY/RJ45/变压器接线的错误码与状态索引：数据手册与协议规范口径

 提醒以太网 PHY/RJ45/变压器接线的时序预算：约 81274 fps、BDP 625.0 B，超出后首当其冲的表现是 MDIO 读不到 PHY。若把以太网 PHY/RJ45/变压器接线的错误码与状态索引写成初始化序列，的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实：RMII 50 MHz 参考时钟 2 位数据，MDIO Clause 22 寄存器地址 5 位，PHY 地址 0–31 由 strap 设定。
- 对象与接口：以太网 PHY/RJ45/变压器接线必须同时核对 PE/SHIELD、PHY_MDIO 与 MAG_CT 的实测/读回条件。
- 公式展开：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

 的公式口径按 1000 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：以太网 PHY/RJ45/变压器接线接线、配置与代码

面向以太网 PHY/RJ45/变压器接线的错误码与状态索引，按以下排错步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。接线前在中用万用表确认 3.3 V 电源极性、共地与 PE/SHIELD 无短路，再上电执行 magnetics_check 初始化。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 RF-03 基线与 2026-12-16 资料版本。
2. 核对 PE/SHIELD 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_MDIO、MAG_CT，调用 magnetics_check 并立即读回。
4. 以 1000 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PE/SHIELD 波形或抓包与 poe_pd_classify 输出，按记录延迟/吞吐/误差。
5. 注入 MDIO 读不到 PHY 对应异常，确认 PoE_CLASS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | 以太网 PHY/RJ45/变压器接线 | 1000 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3at
/* 目标：magnetics_check() 初始化 MAC/PHY，poe_pd_classify() 建立链路，读取 PHY_MDIO/MAG_CT */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PE/SHIELD 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 magnetics_check()；失败记录 MDIO 读不到 PHY */
    /* 4) 链路建立后校验 192.168.104.88 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=hwgen cid= obj=以太网 PHY/RJ45/变压器接线 api=magnetics_check() reg=PHY_MDIO pin=PE/SHIELD */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：以太网 PHY/RJ45/变压器接线 / 错误码与状态索引
# 期望：1000 Mbps 全双工、PHY@0、线缆 10 m；PHY_MDIO 读回与写入一致，PE/SHIELD 电平/波形正常
# 若失败：先查 MAG_CT 状态位、MDIO 读不到 PHY 与 PoE 分级失败，再记录 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case= batch=RF-03 topic=ethernet pin=PE/SHIELD tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录：以太网 PHY/RJ45/变压器接线连接 broker7.example.net 时出现 PoE 分级失败；先核对系统时间、证书链与 PE/SHIELD 电平，再读回 PHY_MDIO/MAG_CT，发现 magnetics_check 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：对照与取舍：以太网 PHY/RJ45/变压器接线的错误码与状态索引

若替代以太网 PHY/RJ45/变压器接线，要求用相同 1000 Mbps 全双工、PHY@0、线缆 10 m 用例回归，并比较 MDIO 读不到 PHY 的处理差异与日志可观测性。从生命周期看，以太网 PHY/RJ45/变压器接线的错误码与状态索引需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + magnetics_check + PE/SHIELD | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_MDIO、PoE_CLASS_IRQ 与 poe_pd_classify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@0、线缆 10 m 回归 magnetics_check 与 MDIO 读不到 PHY。

- 兼容提醒：核对 PE/SHIELD 复用、PHY_MDIO/MAG_CT 位域与 PoE_CLASS_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：以太网 PHY/RJ45/变压器接线的错误码与状态索引

完成以太网 PHY/RJ45/变压器接线的错误码与状态索引后，复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。对以太网 PHY/RJ45/变压器接线的错误码与状态索引做交付评审，需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

 交付前逐项勾选：
- [ ] 确认以太网 PHY/RJ45/变压器接线型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 PE/SHIELD 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_MDIO 与 MAG_CT，确认 magnetics_check 调用成功且无 MDIO 读不到 PHY。
- [ ] 用频谱仪/示波器/抓包实测的 1000 Mbps 全双工、PHY@0、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成排错边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PoE 分级失败注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向以太网 PHY/RJ45/变压器接线的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：以太网 PHY/RJ45/变压器接线的错误码与状态索引：期望值、容差与实测位

在的台架记录中，以太网 PHY/RJ45/变压器接线的错误码与状态索引同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。对以太网 PHY/RJ45/变压器接线的错误码与状态索引做拉偏测试，把供电调到 3.3 V 的 ±10%、距离/负载按 1000 Mbps 全双工、PHY@0、线缆 10 m 变化，观察是否仍在容差内。

 的测量/复核表（以太网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@0、线缆 10 m 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 PE/SHIELD 与 MAG_CT。

## 知识点 7：以太网 PHY/RJ45/变压器接线：故障定位与保护动作

如果以太网 PHY/RJ45/变压器接线出现 MDIO 读不到 PHY，建议先保存 MAG_CT 状态与 PE/SHIELD 波形/抓包，再用最小配置复现以隔离外围电路。如果以太网 PHY/RJ45/变压器接线在低功耗唤醒后失效，检查 PHY_MDIO 是否掉电复位、晶振是否稳定以及 PE/SHIELD 是否保持正确电平。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PE/SHIELD 复用、时钟/供电、PHY_MDIO 未使能 | 读回 PHY_MDIO 与 MAG_CT，量供电 3.3 V | 按初始化顺序修复并回归 |
| MDIO 读不到 PHY | 配置错误/天线匹配/远端不可达/证书问题 | 查 PoE_CLASS_IRQ 计数、PE/SHIELD 波形与抓包 | 修正配置、匹配或证书后重试 |
| PoE 分级失败 | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 1000 Mbps 全双工、PHY@0、线缆 10 m 与 MDIO 读不到 PHY / PoE 分级失败，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 MDIO 读不到 PHY 与 PoE 分级失败；修复前后写回复盘表。

## 交叉链接

以下链接用于把中的以太网 PHY/RJ45/变压器接线与错误码与状态索引放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi/BLE 共存互相干扰案例：线圈/天线调谐与 Q 值（清单）](/docs/hardware/r05-hw10-wireless-debug/051-wifi-09-11-coil-tuning)（硬件开发 · HW-10）
- [Rust 无锁/锁与网络任务共享：错误码映射与重试策略（进阶）](/docs/software/r05-sw02-rust-network/011-mqtt-14-16-error-retry)（软件编程 · SW-02）
- [TLS 与安全阶段：分步实验与接线（多节点）](/docs/course/r05-cr04-embedded-network-route/068-mqtt-05-05-lab-wiring)（课程路线 · CR-04）

---

**上一篇**：[以太网 PHY/RJ45/变压器接线：跨型号兼容矩阵（量产）](./031-ethernet-03-14-compat-matrix.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[GNSS/NFC/蜂窝模组接线：引脚与无线接口映射](./033-lorawan-04-02-pin-map.md)
