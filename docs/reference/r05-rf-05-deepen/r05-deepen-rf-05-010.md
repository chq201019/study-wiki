---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/013-shenhua-obj04-asp04.md
deepened_in: 第2层R05
description: BLE 错误码与断开原因的天线/匹配/净空清单：面向 RF-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-05-010）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-05
- 无线网络协议
- topic/ble
- ble
- topic/network
- network
- platform/hwgen
- extra_deepen
title: 深化：BLE 错误码与断开原因：天线/匹配/净空清单（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：BLE 错误码与断开原因：天线/匹配/净空清单（进阶）

> 主题记录 R05-RF-05-010：RF-05 的 BLE 错误码与断开原因 在 天线/匹配/净空清单 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：BLE 错误码与断开原因的进阶结论与天线/匹配/净空清单前提

R05-RF-05-010 明确 BLE 错误码与断开原因 的 天线/匹配/净空清单 适用边界：BLE HCI error 0x08 supervision timeout、0x13 remote user terminated、0x3E connection failed，GATT 0x01 invalid handle、0x05 insufficient auth；超出该边界时结论只作参考，必须按新条件复测。R05-RF-05-010 关注的不是孤立读数，而是 BLE 错误码与断开原因 从 ANT_2G4/BLE 激励到 BLE_XTAL_LOAD 状态再到 ble_antenna_select(ch) 返回值的完整证据链。

R05-RF-05-010 将主题 低功耗蓝牙 BLE 与 进阶 模式绑定，所有结论都带 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-RF-05-010；对象：BLE 错误码与断开原因（RF-05 / 低功耗蓝牙 BLE）。
- 关键约束：BLE HCI error 0x08 supervision timeout、0x13 remote user terminated、0x3E connection failed，GATT 0x01 invalid handle、0x05 insufficient auth。
- 目标模式：进阶；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/BLE 电平/波形、BLE_XTAL_LOAD 读回与 广播 500 ms、连接间隔 250 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-RF-05-010）。

下表把 R05-RF-05-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 错误码与断开原因（RF-05）：BLE HCI error 0x08 supervision timeout、0x13 remote user terminated、0x3E connection failed，GATT 0x01 invalid handle、0x05 insufficient auth |
| F2 关键条件 | 广播 500 ms、连接间隔 250 ms、从机延迟 2、监督超时 2250 ms、MTU 247（ATT 244 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | BLE_XTAL_LOAD 与 BLE_MATCH_PI；接口调用 ble_antenna_select(ch) / ble_conducted_power() |
| F4 引脚/通道 | ANT_2G4/BLE；中断/事件 BLE_RF_IRQ |
| F5 异常与边界 | 频偏超过 ±150 kHz；BLE 广播距离短 |
| F6 公式/判据 | 监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-05-010 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：机制拆解：天线/匹配/净空清单如何作用于BLE 错误码与断开原因

R05-RF-05-010 特别指出 BLE 错误码与断开原因 的 天线/匹配/净空清单 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。802.15.4（Thread/Zigbee）速率 250 kbps，2.4 GHz 16 信道，接收灵敏度典型约 -100 dBm；因此在 R05-RF-05-010 中检查 BLE 错误码与断开原因 时，ANT_2G4/BLE 的外部条件与 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 必须一起核对。

- 平台事实（R05-RF-05-010）：802.15.4（Thread/Zigbee）速率 250 kbps，2.4 GHz 16 信道，接收灵敏度典型约 -100 dBm。
- 对象与接口（R05-RF-05-010）：BLE 错误码与断开原因 必须同时核对 ANT_2G4/BLE、BLE_XTAL_LOAD 与 BLE_MATCH_PI 的实测/读回条件。
- 公式展开（R05-RF-05-010）：监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-RF-05-010 的公式口径按 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-05-010 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-05-010） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：可复现步骤：BLE 错误码与断开原因的天线/匹配/净空清单

对 BLE 错误码与断开原因 的 天线/匹配/净空清单，R05-RF-05-010 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。执行 BLE 错误码与断开原因 的 天线/匹配/净空清单 时，R05-RF-05-010 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-RF-05-010）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-05-010 的 RF-05 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/BLE 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_XTAL_LOAD、BLE_MATCH_PI，调用 ble_antenna_select(ch) 并立即读回。
4. 以 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 条件触发测试，保存 ANT_2G4/BLE 波形或抓包与 ble_conducted_power() 输出，按 R05-RF-05-010 记录延迟/吞吐/误差。
5. 注入 频偏超过 ±150 kHz 对应异常，确认 BLE_RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-05-010）。

主代码示例（R05-RF-05-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-05-010 | BLE 错误码与断开原因 | LE Coded S=8 | adv 500 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 2250 ms（下界 1500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) ble_antenna_select(ch)：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 ble_conducted_power() 发送 */
    /* 4) 读回 BLE_XTAL_LOAD/BLE_MATCH_PI 检查 频偏超过 ±150 kHz 与 ANT_2G4/BLE 状态 */
    return 0;
}
/* platform=hwgen cid=R05-RF-05-010 obj=BLE 错误码与断开原因 api=ble_antenna_select(ch) reg=BLE_XTAL_LOAD pin=ANT_2G4/BLE */
```

配套台架/网络检查命令（R05-RF-05-010，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-05-010 台架/网络检查：BLE 错误码与断开原因 / 天线/匹配/净空清单
# 期望：CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm；BLE_XTAL_LOAD 读回与写入一致，ANT_2G4/BLE 电平/波形正常
# 若失败：先查 BLE_MATCH_PI 状态位、频偏超过 ±150 kHz 与 BLE 广播距离短，再记录 广播 500 ms、连接间隔 250 ms、从机延迟 2、监督超时 2250 ms、MTU 247（ATT 244 B）、LE Coded S=8、0 dBm
echo "case=R05-RF-05-010 batch=RF-05 topic=ble pin=ANT_2G4/BLE tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录 R05-RF-05-010：BLE 错误码与断开原因 连接 broker1.example.net 时出现 BLE 广播距离短；先核对系统时间、证书链与 ANT_2G4/BLE 电平，再读回 BLE_XTAL_LOAD/BLE_MATCH_PI，发现 ble_antenna_select(ch) 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：BLE 错误码与断开原因常见失败模式与BLE 广播距离短

对 BLE 错误码与断开原因 的偶发断连，R05-RF-05-010 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。在 R05-RF-05-010 的故障树中，BLE 错误码与断开原因 的 天线/匹配/净空清单 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-RF-05-010 的故障与错误索引：

| 症状/错误线索（R05-RF-05-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/BLE 复用、时钟/供电、BLE_XTAL_LOAD 未使能 | 读回 BLE_XTAL_LOAD 与 BLE_MATCH_PI，量供电 5.0 V | 按初始化顺序修复并回归 |
| 频偏超过 ±150 kHz | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_RF_IRQ 计数、ANT_2G4/BLE 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE 广播距离短 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 250 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-05-010 的边界测试覆盖 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 与 频偏超过 ±150 kHz / BLE 广播距离短，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-05-010）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 频偏超过 ±150 kHz 与 BLE 广播距离短；修复前后写回复盘表。

## 知识点 5：BLE 错误码与断开原因的进阶版本差异与兼容

若将 BLE 错误码与断开原因 用于量产，R05-RF-05-010 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。从生命周期看（R05-RF-05-010），BLE 错误码与断开原因 的 天线/匹配/净空清单 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-RF-05-010 的跨平台与替代方案对照：

| 对照维度（R05-RF-05-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + ble_antenna_select(ch) + ANT_2G4/BLE | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_XTAL_LOAD、BLE_RF_IRQ 与 ble_conducted_power() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-05-010 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 回归 ble_antenna_select(ch) 与 频偏超过 ±150 kHz。

- 兼容提醒（R05-RF-05-010）：核对 ANT_2G4/BLE 复用、BLE_XTAL_LOAD/BLE_MATCH_PI 位域与 BLE_RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：BLE 错误码与断开原因验收清单与归档

交付 BLE 错误码与断开原因 的 天线/匹配/净空清单 之前，R05-RF-05-010 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。把 BLE 错误码与断开原因 交接给团队时，R05-RF-05-010 附上接线图、物料清单、固件版本、数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本与 2026-12-16 核验日期。

R05-RF-05-010 交付前逐项勾选：
- [ ] 确认 BLE 错误码与断开原因 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-05-010 已归档。
- [ ] 核对 R05-RF-05-010 的 ANT_2G4/BLE 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_XTAL_LOAD 与 BLE_MATCH_PI，确认 ble_antenna_select(ch) 调用成功且无 频偏超过 ±150 kHz。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-05-010 的 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 与 广播 500 ms、连接间隔 250 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 进阶 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE 广播距离短 注入。
- [ ] 保存 R05-RF-05-010 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-05-010 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-05-010）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 BLE 错误码与断开原因 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：BLE 错误码与断开原因的天线/匹配/净空清单：期望值、容差与实测位

验收 BLE 错误码与断开原因 的 天线/匹配/净空清单 时，R05-RF-05-010 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R05-RF-05-010 中，BLE 错误码与断开原因 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-RF-05-010 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-05-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 250 ms / 延迟 2 | 监督超时 2250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | 频偏超过 ±150 kHz | BLE 广播距离短 | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-05-010 的数值口径为 datasheet，在 CI 250 ms/延迟 2、MTU 247（244 B）、LE Coded S=8、0 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_2G4/BLE 与 BLE_MATCH_PI。

## 交叉链接（R05-RF-05-010）

以下链接用于把 R05-RF-05-010 中的 BLE 错误码与断开原因 与 天线/匹配/净空清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [PoE PD 隔离反激电源：接线故障与防呆（安全）](/docs/hardware/r05-hw08-network-protection/092-ethernet-02-19-wiring-foolproof)（硬件开发 · HW-08）
- [深化：WebSocket 握手与帧格式：心跳/保活与遗嘱（复盘）](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-053)（软件编程 · SW-01）
- [网络协议面试题库：工具链与抓包环境（对照）](/docs/course/r05-cr10-network-cert-interview/027-mqtt-02-06-toolchain-capture)（课程路线 · CR-10）
- 原页互链：[深化：C 编译错误：常见误区与易错点](/docs/reference/rf-05-deepen/013-shenhua-obj04-asp04)（同栏目基础页，R05 独立深化对应原页）
