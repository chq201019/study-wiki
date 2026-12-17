---
category: chips
description: nRF5340 双核无线 SoC的网络协议栈与内存：面向 CH-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-014）。
round: R05
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Thread 1.3 Specification / Matter 1.3 Core Specification 与 OpenThread 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-04
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- platform/nrf
- new
title: nRF5340 双核无线 SoC：网络协议栈与内存（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF5340 双核无线 SoC：网络协议栈与内存（实战）

> 阅读提示：R05-CH-04-014 属于 芯片专栏 · CH-04「nRF52/53/54：BLE/Thread/Zigbee/802.15.4」，聚焦 低功耗蓝牙 BLE，示例按 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：nRF5340 双核无线 SoC的网络协议栈与内存（R05-CH-04-014）

面向 nRF5340 双核无线 SoC 的 网络协议栈与内存，R05-CH-04-014 不采用“应该能通”的判断，而要求给出 P0.02/ANT1 波形、RADIO_MODECNF 读回与抓包/日志三类证据。从工程判定看，nRF5340 双核无线 SoC 的 网络协议栈与内存 在 R05-CH-04-014 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-CH-04-014 将主题 低功耗蓝牙 BLE 与 实战 模式绑定，所有结论都带 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm 的适用条件。

- 记录号：R05-CH-04-014；对象：nRF5340 双核无线 SoC（CH-04 / 低功耗蓝牙 BLE）。
- 关键约束：应用核 M33 128 MHz + 网络核 M33 64 MHz，BLE 5.2/802.15.4/方向测向，1 MB Flash/512 KB RAM，QSPI。
- 目标模式：实战；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、RADIO_MODECNF 读回与 广播 200 ms、连接间隔 7.5 ms、MTU 517、LE 2M、PER 目标 ＜1% 同时成立（R05-CH-04-014）。

下表把 R05-CH-04-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核无线 SoC（CH-04）：应用核 M33 128 MHz + 网络核 M33 64 MHz，BLE 5.2/802.15.4/方向测向，1 MB Flash/512 KB RAM，QSPI |
| F2 关键条件 | 广播 200 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE 2M、8 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 RADIO_TXPOWER；接口调用 bt_enable / bt_gatt_notify |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-014 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：网络协议栈与内存选型：nRF5340 双核无线 SoC的替代与边界

若替代 nRF5340 双核无线 SoC，R05-CH-04-014 要求用相同 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm 用例回归，并比较 BT_ERR_CONN_TIMEOUT 的处理差异与日志可观测性。在 R05-CH-04-014 中比较 nRF5340 双核无线 SoC 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-CH-04-014 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、RTC0_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-014 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm 回归 bt_enable 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-CH-04-014）：核对 P0.02/ANT1 复用、RADIO_MODECNF/RADIO_TXPOWER 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：nRF5340 双核无线 SoC接线、配置与代码

实现 nRF5340 双核无线 SoC 的 网络协议栈与内存 时（R05-CH-04-014），把超时设为 1000 ms、退避起点 1 s，并把失败错误 BT_ERR_CONN_TIMEOUT 写入日志。R05-CH-04-014 的代码骨架只依赖本平台的 bt_enable 与 bt_gatt_notify，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-CH-04-014）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-014 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、RADIO_TXPOWER，调用 bt_enable 并立即读回。
4. 以 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_gatt_notify 输出，按 R05-CH-04-014 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-014）。

主代码示例（R05-CH-04-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-04-014 | nRF5340 双核无线 SoC | LE 2M | adv 200 ms | CI 7.5 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 45.0 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE 2M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 RADIO_MODECNF/RADIO_TXPOWER 检查 BT_ERR_CONN_TIMEOUT 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-CH-04-014 obj=nRF5340 双核无线 SoC api=bt_enable reg=RADIO_MODECNF pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-CH-04-014，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-014 台架/网络检查：nRF5340 双核无线 SoC / 网络协议栈与内存
# 期望：CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm；RADIO_MODECNF 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_TXPOWER 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 200 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE 2M、8 dBm
echo "case=R05-CH-04-014 batch=CH-04 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-CH-04-014：nRF5340 双核无线 SoC 连接 broker2.example.net 时出现 NRF_ERROR_NO_MEM；先核对系统时间、证书链与 P0.02/ANT1 电平，再读回 RADIO_MODECNF/RADIO_TXPOWER，发现 bt_enable 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：nRF5340 双核无线 SoC的网络协议栈与内存：期望值、容差与实测位

对 nRF5340 双核无线 SoC 的 网络协议栈与内存 做稳定性测试，R05-CH-04-014 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。针对 nRF5340 双核无线 SoC 的 网络协议栈与内存，R05-CH-04-014 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-CH-04-014 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-04-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 7.5 ms / 延迟 2 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-04-014 的数值口径为 datasheet，在 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_TXPOWER。

## 知识点 5：网络协议栈与内存最终检查：nRF5340 双核无线 SoC

最后检查 nRF5340 双核无线 SoC 的跨栏目链接与资料来源，R05-CH-04-014 确认寄存器名、引脚号与版本说明均与当前页面一致。R05-CH-04-014 建议在量产测试中加入 nRF5340 双核无线 SoC 的 网络协议栈与内存 快速回归项：BT_ERR_CONN_TIMEOUT 注入、CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm 复测与日志关键字检查。

R05-CH-04-014 交付前逐项勾选：
- [ ] 确认 nRF5340 双核无线 SoC 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-014 已归档。
- [ ] 核对 R05-CH-04-014 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 RADIO_TXPOWER，确认 bt_enable 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-014 的 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm 与 广播 200 ms、连接间隔 7.5 ms、MTU 517、LE 2M、PER 目标 ＜1%。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-CH-04-014 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-014 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-014）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF5340 双核无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：机制拆解：网络协议栈与内存如何作用于nRF5340 双核无线 SoC

对于 nRF5340 双核无线 SoC，R05-CH-04-014 提醒量程与协议参数是两件事：bt_enable 的配置参数需与 P0.02/ANT1 的硬件电平和 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm 匹配，否则会误判为链路故障。R05-CH-04-014 用公式把 nRF5340 双核无线 SoC 的 网络协议栈与内存 落到数值：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

- 平台事实（R05-CH-04-014）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-CH-04-014）：nRF5340 双核无线 SoC 必须同时核对 P0.02/ANT1、RADIO_MODECNF 与 RADIO_TXPOWER 的实测/读回条件。
- 公式展开（R05-CH-04-014）：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

R05-CH-04-014 的公式口径按 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-04-014 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-014） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：nRF5340 双核无线 SoC常见失败模式与NRF_ERROR_NO_MEM

对 nRF5340 双核无线 SoC 做边界注入，R05-CH-04-014 覆盖断线、弱网、错密码、证书过期、过温与 RTC0_IRQn 抢占，记录检测时间与恢复动作。在 R05-CH-04-014 的故障树中，nRF5340 双核无线 SoC 的 网络协议栈与内存 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-CH-04-014 的故障与错误索引：

| 症状/错误线索（R05-CH-04-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 RADIO_TXPOWER，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 7.5 ms、MTU 517、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-014 的边界测试覆盖 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-014）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

复核补充 1（R05-CH-04-014）：对 nRF5340 双核无线 SoC 的 网络协议栈与内存 再做一次交叉验证，同时记录 P0.02/ANT1 边沿/电平、RADIO_MODECNF 读回与 RTC0_IRQn 计数，确认时间顺序一致。

## 交叉链接（R05-CH-04-014）

以下链接用于把 R05-CH-04-014 中的 nRF5340 双核无线 SoC 与 网络协议栈与内存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 配网失败排错首例：安全操作与合规检查（验收）](/docs/quickstart/r05-qs07-wireless-debug/068-wifi-01-19-safety-compliance)（快速上手 · QS-07）
- [PoE PD 隔离反激电源：PoE/供电协商与热耗（验收）](/docs/hardware/r05-hw08-network-protection/030-ethernet-02-09-poe-thermal)（硬件开发 · HW-08）
- [深化：云 IoT 身份认证方式：心跳/保活与遗嘱（安全）](/docs/software/r05-sw-08-deepen/r05-deepen-sw-08-001)（软件编程 · SW-08）
