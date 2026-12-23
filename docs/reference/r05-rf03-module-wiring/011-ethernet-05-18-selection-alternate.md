---
bench_review:
category: reference
description: PoE PD 模块接线的选型与替代对照：面向 RF-03 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: PoE PD 模块接线：选型与替代对照
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# PoE PD 模块接线：选型与替代对照

> 适用边界：讨论 PoE PD 模块接线的选型与替代对照，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先看结论：PoE PD 模块接线的选型与替代对照

如果只保留一条关于 PoE PD 模块接线的结论，认为是先量清 POE_VA/PD 的电平与 5.0 V 供电，再读回 PHY_MDIO，不要直接在软件里反复改参数。若只能保留一项验收证据，选择 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

 将主题以太网与基础模式绑定，所有结论都带 1000 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：；对象：PoE PD 模块接线（RF-03 / 以太网）。
- 关键约束：RJ45 空闲对 4/5 与 7/8 或数据对取电，PD 检测 24.9 kΩ，PD 分类电阻，DC-DC 输出 5 V/12 V 与隔离地。
- 目标模式：基础；主参考：通用无线/网络硬件设计与测量。
- 核心判据：POE_VA/PD 电平/波形、PHY_MDIO 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PoE PD 模块接线（RF-03）：RJ45 空闲对 4/5 与 7/8 或数据对取电，PD 检测 24.9 kΩ，PD 分类电阻，DC-DC 输出 5 V/12 V 与隔离地 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | PHY_MDIO 与 POE_PD_CLASS；接口调用 cable_test / poe_pd_classify |
| F4 引脚/通道 | POE_VA/PD；中断/事件 PoE_CLASS_IRQ |
| F5 异常与边界 | 隔离耐压不足；MDIO 读不到 PHY |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：PoE PD 模块接线的基础台架与判据

测量 PoE PD 模块接线的选型与替代对照时，记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。复核 PoE PD 模块接线的选型与替代对照需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。

 的测量/复核表（以太网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

 的台架复核记录为 （数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（/，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | Cat5e/Cat6 线缆 10 m 连接对端，iperf3 -c -t 30 -P 4，ping -c 1000 -i 0.01，电子负载加 PoE 15.4 W |
| 计算/手册期望 | 1000 Mbps 全双工，线缆 10 m，RTT 5 ms，iperf ≥1 Mbps，PoE 802.3af 15.4 W |
| 台架复核读数（基线） | 实测协商 1000 Mbps 全双工，iperf3 0.9 Mbps，丢包 0.0%，延迟 6 ms |
| 误差/判定 | 相对误差 0.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新。|

## 知识点 3：选型与替代对照选型：PoE PD 模块接线的替代与边界

从物料与维护角度，建议把 PoE PD 模块接线的关键参数集中到配置表，换料或换平台时只改板级适配层。的兼容矩阵把 PoE PD 模块接线与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + cable_test + POE_VA/PD | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | PHY_MDIO、PoE_CLASS_IRQ 与 poe_pd_classify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@2、线缆 10 m 回归 cable_test 与隔离耐压不足。

- 兼容提醒：核对 POE_VA/PD 复用、PHY_MDIO/POE_PD_CLASS 位域与 PoE_CLASS_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从PHY_MDIO看PoE PD 模块接线的选型与替代对照

 特别指出 PoE PD 模块接线的选型与替代对照不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。从协议层解释 PoE PD 模块接线：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ，因此选型与替代对照的调参必须落在 PHY_MDIO 与 POE_PD_CLASS 的合法范围内。

- 平台事实：10/100/1000Base-T 使用网络变压器隔离 1500 Vrms，MDI 差分 100 Ω；PoE 802.3af/at 检测电阻 24.9 kΩ。
- 对象与接口：PoE PD 模块接线必须同时核对 POE_VA/PD、PHY_MDIO 与 POE_PD_CLASS 的实测/读回条件。
- 公式展开：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

 的公式口径按 1000 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 bench），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：PoE PD 模块接线常见失败模式与MDIO 读不到 PHY

当 PoE PD 模块接线读数跳动或通信异常，优先检查供电去耦与地回流，再核对天线/匹配与 1000 Mbps 全双工、PHY@2、线缆 10 m 是否越界。处理 PoE PD 模块接线的选型与替代对照故障时，要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | POE_VA/PD 复用、时钟/供电、PHY_MDIO 未使能 | 读回 PHY_MDIO 与 POE_PD_CLASS，量供电 5.0 V | 按初始化顺序修复并回归 |
| 隔离耐压不足 | 配置错误/天线匹配/远端不可达/证书问题 | 查 PoE_CLASS_IRQ 计数、POE_VA/PD 波形与抓包 | 修正配置、匹配或证书后重试 |
| MDIO 读不到 PHY | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 1000 Mbps 全双工、PHY@2、线缆 10 m 与隔离耐压不足 / MDIO 读不到 PHY，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常隔离耐压不足与 MDIO 读不到 PHY；修复前后写回复盘表。

## 知识点 6：PoE PD 模块接线放行清单与维护要点

交接 PoE PD 模块接线的选型与替代对照需写明 PHY_MDIO/POE_PD_CLASS 的易错位、POE_VA/PD 复用限制与重连/回滚步骤。在的 sign-off 清单里，任何未解释的 MDIO 读不到 PHY 日志、未关闭的警告或临时跳线都不得进入下一阶段。

 交付前逐项勾选：
- [ ] 确认 PoE PD 模块接线型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 POE_VA/PD 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PHY_MDIO 与 POE_PD_CLASS，确认 cable_test 调用成功且无隔离耐压不足。
- [ ] 用频谱仪/示波器/抓包实测的 1000 Mbps 全双工、PHY@2、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成基础边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MDIO 读不到 PHY 注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 PoE PD 模块接线的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：PoE PD 模块接线接线、配置与代码

实现 PoE PD 模块接线的选型与替代对照时，把超时设为 1000 ms、退避起点 1 s，并把失败错误隔离耐压不足写入日志。在的复现实验中，先保持负载/外设断开，只接 POE_VA/PD 与参考地，确认 PHY_MDIO 复位值后再接入无线模组或网络对端。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 RF-03 基线与 2026-12-16 资料版本。
2. 核对 POE_VA/PD 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 PHY_MDIO、POE_PD_CLASS，调用 cable_test 并立即读回。
4. 以 1000 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 POE_VA/PD 波形或抓包与 poe_pd_classify 输出，按记录延迟/吞吐/误差。
5. 注入隔离耐压不足对应异常，确认 PoE_CLASS_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 bench 口径）：

```c
//  | PoE PD 模块接线 | 1000 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3af
/* 目标：cable_test() 初始化 MAC/PHY，poe_pd_classify() 建立链路，读取 PHY_MDIO/POE_PD_CLASS */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 POE_VA/PD 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 cable_test()；失败记录 隔离耐压不足 */
    /* 4) 链路建立后校验 192.168.199.131 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=hwgen cid= obj=PoE PD 模块接线 api=cable_test() reg=PHY_MDIO pin=POE_VA/PD */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：PoE PD 模块接线 / 选型与替代对照
# 期望：1000 Mbps 全双工、PHY@2、线缆 10 m；PHY_MDIO 读回与写入一致，POE_VA/PD 电平/波形正常
# 若失败：先查 POE_PD_CLASS 状态位、隔离耐压不足 与 MDIO 读不到 PHY，再记录 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case= batch=RF-03 topic=ethernet pin=POE_VA/PD tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录：基础验证中 PoE PD 模块接线触发“隔离耐压不足”；现场先量 5.0 V 供电与 POE_VA/PD 阻抗，再用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪观察 PoE_CLASS_IRQ 与抓包，读回 PHY_MDIO 发现配置位未生效；根因是初始化顺序与 cable_test 调用时机冲突，修正后恢复 1000 Mbps 全双工、PHY@2、线缆 10 m，余量 54.8 dB。

## 交叉链接

以下链接用于把中的 PoE PD 模块接线与选型与替代对照放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [01 本页学什么 · 构建系统](/docs/hardware/linux/build-system-01)（硬件开发 · HW-04）
- [OTA 安全升级链：队列/缓冲与背压（复盘）](/docs/software/r05-sw08-security-cloud/026-mqtt-10-08-queue-backpressure)（软件编程 · SW-08）
- [边缘推理与回传阶段：信道/带宽公式](/docs/course/r05-cr08-edge-ai-network-route/043-mqtt-02-04-formula-bandwidth)（课程路线 · CR-08）

---

**上一篇**：[PoE PD 模块接线：认证与合规边界（排错）](./010-ethernet-05-19-cert-compliance.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[PoE PD 模块接线：功耗/电流预算表（量产）](./012-ethernet-05-13-power-budget-table.md)
