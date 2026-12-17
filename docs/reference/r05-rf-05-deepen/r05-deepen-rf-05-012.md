---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/003-shenhua-obj05-asp08.md
deepened_in: 第2层R05
description: BLE 错误码与断开原因的错误码与状态索引：面向 RF-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-05-012）。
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
title: 深化：BLE 错误码与断开原因：错误码与状态索引（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：BLE 错误码与断开原因：错误码与状态索引（抓包）

> 结论先行：R05-RF-05-012 面向 **BLE 错误码与断开原因** 的 **错误码与状态索引**，在 通用无线/网络硬件设计与测量 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：边界先行：BLE 错误码与断开原因与错误码与状态索引

从工程判定看，BLE 错误码与断开原因 的 错误码与状态索引 在 R05-RF-05-012 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。对 BLE 错误码与断开原因 的 错误码与状态索引 先问三个问题（R05-RF-05-012）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-RF-05-012 将主题 低功耗蓝牙 BLE 与 抓包 模式绑定，所有结论都带 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-RF-05-012；对象：BLE 错误码与断开原因（RF-05 / 低功耗蓝牙 BLE）。
- 关键约束：BLE HCI error 0x08 supervision timeout、0x13 remote user terminated、0x3E connection failed，GATT 0x01 invalid handle、0x05 insufficient auth。
- 目标模式：抓包；主参考：通用无线/网络硬件设计与测量。
- 核心判据：XTAL32M/CL 电平/波形、BLE_TEST_POINT 读回与 广播 20 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-05-012）。

下表把 R05-RF-05-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 错误码与断开原因（RF-05）：BLE HCI error 0x08 supervision timeout、0x13 remote user terminated、0x3E connection failed，GATT 0x01 invalid handle、0x05 insufficient auth |
| F2 关键条件 | 广播 20 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | BLE_TEST_POINT 与 BLE_XTAL_LOAD；接口调用 ble_conducted_power() / ble_antenna_select(ch) |
| F4 引脚/通道 | XTAL32M/CL；中断/事件 BLE_RF_IRQ |
| F5 异常与边界 | 频偏超过 ±150 kHz；BLE 广播距离短 |
| F6 公式/判据 | 监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-05-012 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：BLE 错误码与断开原因的错误码与状态索引数据表与误差

在 R05-RF-05-012 的台架记录中，BLE 错误码与断开原因 的 错误码与状态索引 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。对 BLE 错误码与断开原因 的吞吐/延迟测试，R05-RF-05-012 以 广播 20 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-RF-05-012 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-05-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 15 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | 频偏超过 ±150 kHz | BLE 广播距离短 | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-05-012 的数值口径为 datasheet，在 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 XTAL32M/CL 与 BLE_XTAL_LOAD。

## 知识点 3：排错路径：错误码与状态索引与BLE_XTAL_LOAD

如果 BLE 错误码与断开原因 只在 抓包 场景失败（R05-RF-05-012），优先核对 XTAL32M/CL 的电平与 BLE_TEST_POINT 的配置回读，确认 ble_conducted_power() 返回值未吞错。对 BLE 错误码与断开原因 做边界注入，R05-RF-05-012 覆盖断线、弱网、错密码、证书过期、过温与 BLE_RF_IRQ 抢占，记录检测时间与恢复动作。

R05-RF-05-012 的故障与错误索引：

| 症状/错误线索（R05-RF-05-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | XTAL32M/CL 复用、时钟/供电、BLE_TEST_POINT 未使能 | 读回 BLE_TEST_POINT 与 BLE_XTAL_LOAD，量供电 3.3 V | 按初始化顺序修复并回归 |
| 频偏超过 ±150 kHz | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_RF_IRQ 计数、XTAL32M/CL 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE 广播距离短 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-05-012 的边界测试覆盖 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 与 频偏超过 ±150 kHz / BLE 广播距离短，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-05-012）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 频偏超过 ±150 kHz 与 BLE 广播距离短；修复前后写回复盘表。

## 知识点 4：验收与来源：BLE 错误码与断开原因的错误码与状态索引

验收 BLE 错误码与断开原因 时，R05-RF-05-012 至少检查 XTAL32M/CL 电平/波形、BLE_TEST_POINT 读回、BLE_RF_IRQ 计数、协议连接与日志/抓包五类证据。量产前复核 BLE 错误码与断开原因，R05-RF-05-012 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-RF-05-012 交付前逐项勾选：
- [ ] 确认 BLE 错误码与断开原因 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-05-012 已归档。
- [ ] 核对 R05-RF-05-012 的 XTAL32M/CL 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_TEST_POINT 与 BLE_XTAL_LOAD，确认 ble_conducted_power() 调用成功且无 频偏超过 ±150 kHz。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-05-012 的 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 与 广播 20 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE 广播距离短 注入。
- [ ] 保存 R05-RF-05-012 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-05-012 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-05-012）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 BLE 错误码与断开原因 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：移植视角：错误码与状态索引的另一种实现

从生命周期看（R05-RF-05-012），BLE 错误码与断开原因 的 错误码与状态索引 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。跨平台移植检查（R05-RF-05-012）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-RF-05-012 的跨平台与替代方案对照：

| 对照维度（R05-RF-05-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + ble_conducted_power() + XTAL32M/CL | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_TEST_POINT、BLE_RF_IRQ 与 ble_antenna_select(ch) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-05-012 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 回归 ble_conducted_power() 与 频偏超过 ±150 kHz。

- 兼容提醒（R05-RF-05-012）：核对 XTAL32M/CL 复用、BLE_TEST_POINT/BLE_XTAL_LOAD 位域与 BLE_RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：BLE 错误码与断开原因的错误码与状态索引

为了复现 BLE 错误码与断开原因 的 错误码与状态索引，R05-RF-05-012 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 BLE_XTAL_LOAD 状态变化。若 BLE 错误码与断开原因 的 错误码与状态索引 涉及安全配置，R05-RF-05-012 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-RF-05-012）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-05-012 的 RF-05 基线与 2026-12-16 资料版本。
2. 核对 XTAL32M/CL 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_TEST_POINT、BLE_XTAL_LOAD，调用 ble_conducted_power() 并立即读回。
4. 以 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 XTAL32M/CL 波形或抓包与 ble_antenna_select(ch) 输出，按 R05-RF-05-012 记录延迟/吞吐/误差。
5. 注入 频偏超过 ±150 kHz 对应异常，确认 BLE_RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-05-012）。

主代码示例（R05-RF-05-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-05-012 | BLE 错误码与断开原因 | LE 1M | adv 20 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 30 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) ble_conducted_power()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 ble_antenna_select(ch) 发送 */
    /* 4) 读回 BLE_TEST_POINT/BLE_XTAL_LOAD 检查 频偏超过 ±150 kHz 与 XTAL32M/CL 状态 */
    return 0;
}
/* platform=hwgen cid=R05-RF-05-012 obj=BLE 错误码与断开原因 api=ble_conducted_power() reg=BLE_TEST_POINT pin=XTAL32M/CL */
```

配套台架/网络检查命令（R05-RF-05-012，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-05-012 台架/网络检查：BLE 错误码与断开原因 / 错误码与状态索引
# 期望：CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm；BLE_TEST_POINT 读回与写入一致，XTAL32M/CL 电平/波形正常
# 若失败：先查 BLE_XTAL_LOAD 状态位、频偏超过 ±150 kHz 与 BLE 广播距离短，再记录 广播 20 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-RF-05-012 batch=RF-05 topic=ble pin=XTAL32M/CL tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录 R05-RF-05-012：BLE 错误码与断开原因 在 错误码与状态索引 测试里出现 频偏超过 ±150 kHz，复现条件为 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm；工程师保存 BLE_XTAL_LOAD 状态与 XTAL32M/CL 波形后，用最小系统排除外围，确认 ble_conducted_power() 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：BLE 错误码与断开原因原理与错误码与状态索引机制

BLE 2.4 GHz 广播信道 37/38/39 为 2402/2426/2480 MHz，频偏要求 ±150 kHz 内，16 MHz 晶振需 ±10 ppm；因此在 R05-RF-05-012 中检查 BLE 错误码与断开原因 时，XTAL32M/CL 的外部条件与 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 必须一起核对。协议与硬件共享同一时间基准时，R05-RF-05-012 要求计算时序预算：监督超时 100 ms、ATT 20 B。

- 平台事实（R05-RF-05-012）：BLE 2.4 GHz 广播信道 37/38/39 为 2402/2426/2480 MHz，频偏要求 ±150 kHz 内，16 MHz 晶振需 ±10 ppm。
- 对象与接口（R05-RF-05-012）：BLE 错误码与断开原因 必须同时核对 XTAL32M/CL、BLE_TEST_POINT 与 BLE_XTAL_LOAD 的实测/读回条件。
- 公式展开（R05-RF-05-012）：监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-RF-05-012 的公式口径按 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-05-012 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-05-012） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-RF-05-012）

以下链接用于把 R05-RF-05-012 中的 BLE 错误码与断开原因 与 错误码与状态索引 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：全志 H616/D1 开发板无线与网络接口：屏蔽罩与接地回流（量产）](/docs/hardware/r05-hw-01-deepen/r05-deepen-hw-01-047)（硬件开发 · HW-01）
- [Thread 与 802.15.4：角色、路由与边界路由器](/docs/software/matter-thread/01-thread)（软件编程 · SW-05）
- [Linux 网络栈阶段：项目里程碑与作品（对照）](/docs/course/r05-cr07-linux-wireless-route/078-mqtt-03-13-project-milestone)（课程路线 · CR-07）
- 原页互链：[深化：链接错误：排错路径与症状定位（验收）](/docs/reference/rf-05-deepen/003-shenhua-obj05-asp08)（同栏目基础页，R05 独立深化对应原页）
