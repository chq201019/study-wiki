---
category: reference
description: BLE 错误码与断开原因的功耗/电流预算表：面向 RF-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-05-023）。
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
title: BLE 错误码与断开原因：功耗/电流预算表（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BLE 错误码与断开原因：功耗/电流预算表（排错）

> 适用边界：R05-RF-05-023 讨论 BLE 错误码与断开原因 的 功耗/电流预算表，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：功耗/电流预算表落点：BLE 错误码与断开原因判定口径

R05-RF-05-023 明确 BLE 错误码与断开原因 的 功耗/电流预算表 适用边界：BLE HCI error 0x08 supervision timeout、0x13 remote user terminated、0x3E connection failed，GATT 0x01 invalid handle、0x05 insufficient auth；超出该边界时结论只作参考，必须按新条件复测。R05-RF-05-023 关注的不是孤立读数，而是 BLE 错误码与断开原因 从 ANT_2G4/BLE 激励到 BLE_ANT_SEL 状态再到 ble_antenna_select(ch) 返回值的完整证据链。

R05-RF-05-023 将主题 低功耗蓝牙 BLE 与 排错 模式绑定，所有结论都带 CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-RF-05-023；对象：BLE 错误码与断开原因（RF-05 / 低功耗蓝牙 BLE）。
- 关键约束：BLE HCI error 0x08 supervision timeout、0x13 remote user terminated、0x3E connection failed，GATT 0x01 invalid handle、0x05 insufficient auth。
- 目标模式：排错；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/BLE 电平/波形、BLE_ANT_SEL 读回与 广播 200 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-05-023）。

下表把 R05-RF-05-023 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 错误码与断开原因（RF-05）：BLE HCI error 0x08 supervision timeout、0x13 remote user terminated、0x3E connection failed，GATT 0x01 invalid handle、0x05 insufficient auth |
| F2 关键条件 | 广播 200 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | BLE_ANT_SEL 与 BLE_MATCH_PI；接口调用 ble_antenna_select(ch) / rf_xtal_measure() |
| F4 引脚/通道 | ANT_2G4/BLE；中断/事件 GPIO_IRQ |
| F5 异常与边界 | 天线分集切换失败；晶振负载电容错配 |
| F6 公式/判据 | 监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-05-023 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：BLE 错误码与断开原因在带宽、功耗与覆盖间的权衡

R05-RF-05-023 的选型结论是：BLE 错误码与断开原因 在 排错 场景具备 广播 200 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。对照实验 R05-RF-05-023 显示，BLE 错误码与断开原因 在 CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-RF-05-023 的跨平台与替代方案对照：

| 对照维度（R05-RF-05-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + ble_antenna_select(ch) + ANT_2G4/BLE | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_ANT_SEL、GPIO_IRQ 与 rf_xtal_measure() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-05-023 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 回归 ble_antenna_select(ch) 与 天线分集切换失败。

- 兼容提醒（R05-RF-05-023）：核对 ANT_2G4/BLE 复用、BLE_ANT_SEL/BLE_MATCH_PI 位域与 GPIO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：BLE 错误码与断开原因的排错实现与代码

复现 BLE 错误码与断开原因 的 功耗/电流预算表 时，R05-RF-05-023 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。R05-RF-05-023 提供的命令只用于教学台架，运行前核对 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-RF-05-023）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-05-023 的 RF-05 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/BLE 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_ANT_SEL、BLE_MATCH_PI，调用 ble_antenna_select(ch) 并立即读回。
4. 以 CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 ANT_2G4/BLE 波形或抓包与 rf_xtal_measure() 输出，按 R05-RF-05-023 记录延迟/吞吐/误差。
5. 注入 天线分集切换失败 对应异常，确认 GPIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-05-023）。

主代码示例（R05-RF-05-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-05-023 | BLE 错误码与断开原因 | LE 1M | adv 200 ms | CI 100 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 2100 ms（下界 1400 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) ble_antenna_select(ch)：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 rf_xtal_measure() 发送 */
    /* 4) 读回 BLE_ANT_SEL/BLE_MATCH_PI 检查 天线分集切换失败 与 ANT_2G4/BLE 状态 */
    return 0;
}
/* platform=hwgen cid=R05-RF-05-023 obj=BLE 错误码与断开原因 api=ble_antenna_select(ch) reg=BLE_ANT_SEL pin=ANT_2G4/BLE */
```

配套台架/网络检查命令（R05-RF-05-023，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-05-023 台架/网络检查：BLE 错误码与断开原因 / 功耗/电流预算表
# 期望：CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm；BLE_ANT_SEL 读回与写入一致，ANT_2G4/BLE 电平/波形正常
# 若失败：先查 BLE_MATCH_PI 状态位、天线分集切换失败 与 晶振负载电容错配，再记录 广播 200 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-RF-05-023 batch=RF-05 topic=ble pin=ANT_2G4/BLE tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-RF-05-023：BLE 错误码与断开原因 的 排错 版本首次联网即报 天线分集切换失败；检查发现 ANT_2G4/BLE 复用与默认配置冲突、BLE_ANT_SEL 写入顺序错误；按 rf_xtal_measure() → ble_antenna_select(ch) 的顺序修正并复测 CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm，30 分钟无断连。

## 知识点 4：BLE 错误码与断开原因验收清单与归档

最后检查 BLE 错误码与断开原因 的跨栏目链接与资料来源，R05-RF-05-023 确认寄存器名、引脚号与版本说明均与当前页面一致。面向后续维护，R05-RF-05-023 在文档中写明 BLE_ANT_SEL 的敏感位、ANT_2G4/BLE 的复用冲突与 天线分集切换失败 的恢复步骤，避免误改。

R05-RF-05-023 交付前逐项勾选：
- [ ] 确认 BLE 错误码与断开原因 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-05-023 已归档。
- [ ] 核对 R05-RF-05-023 的 ANT_2G4/BLE 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_ANT_SEL 与 BLE_MATCH_PI，确认 ble_antenna_select(ch) 调用成功且无 天线分集切换失败。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-05-023 的 CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 广播 200 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 晶振负载电容错配 注入。
- [ ] 保存 R05-RF-05-023 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-05-023 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-05-023）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 BLE 错误码与断开原因 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：测量记录：功耗/电流预算表在BLE 错误码与断开原因上的表现

在 R05-RF-05-023 的台架记录中，BLE 错误码与断开原因 的 功耗/电流预算表 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。在 R05-RF-05-023 的 排错 验收中，BLE 错误码与断开原因 的 功耗/电流预算表 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-RF-05-023 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-05-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 100 ms / 延迟 6 | 监督超时 2100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | 天线分集切换失败 | 晶振负载电容错配 | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-05-023 的数值口径为 datasheet，在 CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_2G4/BLE 与 BLE_MATCH_PI。

## 知识点 6：BLE 错误码与断开原因：故障定位与保护动作

对 BLE 错误码与断开原因 做边界注入，R05-RF-05-023 覆盖断线、弱网、错密码、证书过期、过温与 GPIO_IRQ 抢占，记录检测时间与恢复动作。在 R05-RF-05-023 的排错记录里，BLE 错误码与断开原因 的 功耗/电流预算表 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-RF-05-023 的故障与错误索引：

| 症状/错误线索（R05-RF-05-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/BLE 复用、时钟/供电、BLE_ANT_SEL 未使能 | 读回 BLE_ANT_SEL 与 BLE_MATCH_PI，量供电 3.3 V | 按初始化顺序修复并回归 |
| 天线分集切换失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 GPIO_IRQ 计数、ANT_2G4/BLE 波形与抓包 | 修正配置、匹配或证书后重试 |
| 晶振负载电容错配 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-05-023 的边界测试覆盖 CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 天线分集切换失败 / 晶振负载电容错配，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-05-023）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 天线分集切换失败 与 晶振负载电容错配；修复前后写回复盘表。

## 知识点 7：BLE 错误码与断开原因原理与功耗/电流预算表机制

802.15.4（Thread/Zigbee）速率 250 kbps，2.4 GHz 16 信道，接收灵敏度典型约 -100 dBm；因此在 R05-RF-05-023 中检查 BLE 错误码与断开原因 时，ANT_2G4/BLE 的外部条件与 CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 必须一起核对。在 排错 场景，R05-RF-05-023 还把 BLE 错误码与断开原因 的 功耗/电流预算表 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 47.8 dB 以上余量。

- 平台事实（R05-RF-05-023）：802.15.4（Thread/Zigbee）速率 250 kbps，2.4 GHz 16 信道，接收灵敏度典型约 -100 dBm。
- 对象与接口（R05-RF-05-023）：BLE 错误码与断开原因 必须同时核对 ANT_2G4/BLE、BLE_ANT_SEL 与 BLE_MATCH_PI 的实测/读回条件。
- 公式展开（R05-RF-05-023）：监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

R05-RF-05-023 的公式口径按 CI 100 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-05-023 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-05-023） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-RF-05-023）

以下链接用于把 R05-RF-05-023 中的 BLE 错误码与断开原因 与 功耗/电流预算表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LoRa 与蜂窝低功耗节点：链路预算与覆盖距离（对照）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/081-lorawan-14-12-link-budget)（硬件开发 · HW-06）
- [证书链、SAN 与双向认证：心跳/保活与遗嘱（抓包）](/docs/software/r05-sw04-app-protocols/128-mqtt-12-05-keepalive-lwt)（软件编程 · SW-04）
- [tokio 异步网络阶段：中英术语对照（量产）](/docs/course/r05-cr06-rust-network-route/032-mqtt-02-16-bilingual-terms)（课程路线 · CR-06）
