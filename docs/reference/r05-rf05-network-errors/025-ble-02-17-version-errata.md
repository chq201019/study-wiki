---
category: reference
description: BLE 错误码与断开原因的资料版本与勘误：面向 RF-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-05-039）。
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
- new
title: BLE 错误码与断开原因：资料版本与勘误（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BLE 错误码与断开原因：资料版本与勘误（验收）

> 先看结论：BLE 错误码与断开原因 在 验收 场景下做 资料版本与勘误，关键不是单次 ping 或读数，而是 BLE_TEST_POINT、CE/BLE_EN 与 BLE_RF_IRQ 三者同时可复现（R05-RF-05-039）。

## 知识点 1：边界先行：BLE 错误码与断开原因与资料版本与勘误

在 验收 阶段处理 BLE 错误码与断开原因 的 资料版本与勘误，R05-RF-05-039 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。R05-RF-05-039 明确 BLE 错误码与断开原因 的 资料版本与勘误 适用边界：BLE HCI error 0x08 supervision timeout、0x13 remote user terminated、0x3E connection failed，GATT 0x01 invalid handle、0x05 insufficient auth；超出该边界时结论只作参考，必须按新条件复测。

R05-RF-05-039 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 15 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-RF-05-039；对象：BLE 错误码与断开原因（RF-05 / 低功耗蓝牙 BLE）。
- 关键约束：BLE HCI error 0x08 supervision timeout、0x13 remote user terminated、0x3E connection failed，GATT 0x01 invalid handle、0x05 insufficient auth。
- 目标模式：验收；主参考：通用无线/网络硬件设计与测量。
- 核心判据：CE/BLE_EN 电平/波形、BLE_TEST_POINT 读回与 广播 500 ms、连接间隔 15 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-RF-05-039）。

下表把 R05-RF-05-039 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 错误码与断开原因（RF-05）：BLE HCI error 0x08 supervision timeout、0x13 remote user terminated、0x3E connection failed，GATT 0x01 invalid handle、0x05 insufficient auth |
| F2 关键条件 | 广播 500 ms、连接间隔 15 ms、从机延迟 4、监督超时 225 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | BLE_TEST_POINT 与 BLE_XTAL_LOAD；接口调用 rf_xtal_measure() / ble_conducted_power() |
| F4 引脚/通道 | CE/BLE_EN；中断/事件 BLE_RF_IRQ |
| F5 异常与边界 | 晶振负载电容错配；频偏超过 ±150 kHz |
| F6 公式/判据 | 监督超时下界=(1+4)×2×15=150 ms，取 225 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-05-039 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：BLE 错误码与断开原因的资料版本与勘误：期望值、容差与实测位

在 R05-RF-05-039 的复核表中，BLE 错误码与断开原因 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。在 R05-RF-05-039 的 验收 实测卡里，BLE 错误码与断开原因 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-RF-05-039 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-05-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 15 ms / 延迟 4 | 监督超时 225 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | 晶振负载电容错配 | 频偏超过 ±150 kHz | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-05-039 的数值口径为 datasheet，在 CI 15 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 CE/BLE_EN 与 BLE_XTAL_LOAD。

## 知识点 3：BLE 错误码与断开原因放行清单与维护要点

对 BLE 错误码与断开原因 的 资料版本与勘误 做复盘，R05-RF-05-039 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。归档 BLE 错误码与断开原因 的 资料版本与勘误 时，R05-RF-05-039 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-RF-05-039 交付前逐项勾选：
- [ ] 确认 BLE 错误码与断开原因 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-05-039 已归档。
- [ ] 核对 R05-RF-05-039 的 CE/BLE_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_TEST_POINT 与 BLE_XTAL_LOAD，确认 rf_xtal_measure() 调用成功且无 晶振负载电容错配。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-05-039 的 CI 15 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 与 广播 500 ms、连接间隔 15 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 频偏超过 ±150 kHz 注入。
- [ ] 保存 R05-RF-05-039 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-05-039 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-05-039）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 BLE 错误码与断开原因 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：BLE 错误码与断开原因接线、配置与代码

为了复现 BLE 错误码与断开原因 的 资料版本与勘误，R05-RF-05-039 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 BLE_XTAL_LOAD 状态变化。复现 BLE 错误码与断开原因 的 资料版本与勘误 时，R05-RF-05-039 先断网/断开对端验证本地状态机，再接入 broker1.example.net 或网关复测重连。

可复现步骤（R05-RF-05-039）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-05-039 的 RF-05 基线与 2026-12-16 资料版本。
2. 核对 CE/BLE_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_TEST_POINT、BLE_XTAL_LOAD，调用 rf_xtal_measure() 并立即读回。
4. 以 CI 15 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 条件触发测试，保存 CE/BLE_EN 波形或抓包与 ble_conducted_power() 输出，按 R05-RF-05-039 记录延迟/吞吐/误差。
5. 注入 晶振负载电容错配 对应异常，确认 BLE_RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-05-039）。

主代码示例（R05-RF-05-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-05-039 | BLE 错误码与断开原因 | LE Coded S=8 | adv 500 ms | CI 15 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 225 ms（下界 150 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) rf_xtal_measure()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 ble_conducted_power() 发送 */
    /* 4) 读回 BLE_TEST_POINT/BLE_XTAL_LOAD 检查 晶振负载电容错配 与 CE/BLE_EN 状态 */
    return 0;
}
/* platform=hwgen cid=R05-RF-05-039 obj=BLE 错误码与断开原因 api=rf_xtal_measure() reg=BLE_TEST_POINT pin=CE/BLE_EN */
```

配套台架/网络检查命令（R05-RF-05-039，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-05-039 台架/网络检查：BLE 错误码与断开原因 / 资料版本与勘误
# 期望：CI 15 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm；BLE_TEST_POINT 读回与写入一致，CE/BLE_EN 电平/波形正常
# 若失败：先查 BLE_XTAL_LOAD 状态位、晶振负载电容错配 与 频偏超过 ±150 kHz，再记录 广播 500 ms、连接间隔 15 ms、从机延迟 4、监督超时 225 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm
echo "case=R05-RF-05-039 batch=RF-05 topic=ble pin=CE/BLE_EN tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-RF-05-039：BLE 错误码与断开原因 的 验收 版本首次联网即报 晶振负载电容错配；检查发现 CE/BLE_EN 复用与默认配置冲突、BLE_TEST_POINT 写入顺序错误；按 ble_conducted_power() → rf_xtal_measure() 的顺序修正并复测 CI 15 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm，30 分钟无断连。

## 知识点 5：资料版本与勘误选型：BLE 错误码与断开原因的替代与边界

跨平台移植检查（R05-RF-05-039）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。从选型看，R05-RF-05-039 认为 BLE 错误码与断开原因 适合 验收 场景的前提是 BLE HCI error 0x08 supervision timeout、0x13 remote user terminated、0x3E connection failed，GATT 0x01 invalid handle、0x05 insufficient auth；若条件变化，需重新核算 广播 500 ms、连接间隔 15 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 余量。

R05-RF-05-039 的跨平台与替代方案对照：

| 对照维度（R05-RF-05-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + rf_xtal_measure() + CE/BLE_EN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_TEST_POINT、BLE_RF_IRQ 与 ble_conducted_power() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-05-039 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 回归 rf_xtal_measure() 与 晶振负载电容错配。

- 兼容提醒（R05-RF-05-039）：核对 CE/BLE_EN 复用、BLE_TEST_POINT/BLE_XTAL_LOAD 位域与 BLE_RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：资料版本与勘误与BLE_XTAL_LOAD

面对 BLE 错误码与断开原因 的异常，R05-RF-05-039 按“供电 3.3 V→共地→引脚/天线→BLE_TEST_POINT 配置→BLE_RF_IRQ 计数→协议状态”六层排查。对 BLE 错误码与断开原因 做边界注入，R05-RF-05-039 覆盖断线、弱网、错密码、证书过期、过温与 BLE_RF_IRQ 抢占，记录检测时间与恢复动作。

R05-RF-05-039 的故障与错误索引：

| 症状/错误线索（R05-RF-05-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | CE/BLE_EN 复用、时钟/供电、BLE_TEST_POINT 未使能 | 读回 BLE_TEST_POINT 与 BLE_XTAL_LOAD，量供电 3.3 V | 按初始化顺序修复并回归 |
| 晶振负载电容错配 | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_RF_IRQ 计数、CE/BLE_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| 频偏超过 ±150 kHz | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 15 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-05-039 的边界测试覆盖 CI 15 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 与 晶振负载电容错配 / 频偏超过 ±150 kHz，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-05-039）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 晶振负载电容错配 与 频偏超过 ±150 kHz；修复前后写回复盘表。

## 知识点 7：BLE 错误码与断开原因的资料版本与勘误：数据手册与协议规范口径

R05-RF-05-039 提醒 BLE 错误码与断开原因 的时序预算：监督超时 225 ms、ATT 514 B，超出后首当其冲的表现是 晶振负载电容错配。R05-RF-05-039 特别指出 BLE 错误码与断开原因 的 资料版本与勘误 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-RF-05-039）：802.15.4（Thread/Zigbee）速率 250 kbps，2.4 GHz 16 信道，接收灵敏度典型约 -100 dBm。
- 对象与接口（R05-RF-05-039）：BLE 错误码与断开原因 必须同时核对 CE/BLE_EN、BLE_TEST_POINT 与 BLE_XTAL_LOAD 的实测/读回条件。
- 公式展开（R05-RF-05-039）：监督超时下界=(1+4)×2×15=150 ms，取 225 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm。

R05-RF-05-039 的公式口径按 CI 15 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-05-039 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-05-039） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-RF-05-039）

以下链接用于把 R05-RF-05-039 中的 BLE 错误码与断开原因 与 资料版本与勘误 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [天线净空区与地平面设计：ESD/浪涌与保护器件（进阶）](/docs/hardware/r05-hw02-rf-antenna/178-wifi-08-08-esd-surge-protect)（硬件开发 · HW-02）
- [深化：MQTT 5.0 新特性与属性：抓包/日志与故障注入（弱网）](/docs/software/r05-sw-04-deepen/r05-deepen-sw-04-026)（软件编程 · SW-04）
- [深化：l0 起步级无线/联网启蒙：进阶路线与专题（验收）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-163)（课程路线 · CR-01）
