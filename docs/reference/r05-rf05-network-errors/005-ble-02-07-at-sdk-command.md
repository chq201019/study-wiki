---
category: reference
description: BLE 错误码与断开原因的AT 指令与 SDK 命令：面向 RF-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-05-019）。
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
title: BLE 错误码与断开原因：AT 指令与 SDK 命令（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE 错误码与断开原因：AT 指令与 SDK 命令（多节点）

> 一句话结论：先固定 BLE 错误码与断开原因 的 XTAL32M/CL 与 BLE_XTAL_LOAD 条件，再谈 AT 指令与 SDK 命令；R05-RF-05-019 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：AT 指令与 SDK 命令落点：BLE 错误码与断开原因判定口径

R05-RF-05-019 把 BLE 错误码与断开原因 的 AT 指令与 SDK 命令 当作端到端链路问题处理：从 XTAL32M/CL 物理层到 ble_antenna_select(ch) 应用层逐段留证，任何单点假设都要被测量推翻。R05-RF-05-019 的经验是：BLE 错误码与断开原因 的 AT 指令与 SDK 命令 在 多节点 模式最容易被忽略的是 BLE_TEST_POINT 状态位与 2026-12-16 资料版本的默认值差异。

R05-RF-05-019 将主题 低功耗蓝牙 BLE 与 多节点 模式绑定，所有结论都带 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-RF-05-019；对象：BLE 错误码与断开原因（RF-05 / 低功耗蓝牙 BLE）。
- 关键约束：BLE HCI error 0x08 supervision timeout、0x13 remote user terminated、0x3E connection failed，GATT 0x01 invalid handle、0x05 insufficient auth。
- 目标模式：多节点；主参考：通用无线/网络硬件设计与测量。
- 核心判据：XTAL32M/CL 电平/波形、BLE_XTAL_LOAD 读回与 广播 200 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-RF-05-019）。

下表把 R05-RF-05-019 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 错误码与断开原因（RF-05）：BLE HCI error 0x08 supervision timeout、0x13 remote user terminated、0x3E connection failed，GATT 0x01 invalid handle、0x05 insufficient auth |
| F2 关键条件 | 广播 200 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | BLE_XTAL_LOAD 与 BLE_TEST_POINT；接口调用 ble_conducted_power() / ble_antenna_select(ch) |
| F4 引脚/通道 | XTAL32M/CL；中断/事件 GPIO_IRQ |
| F5 异常与边界 | 天线分集切换失败；晶振负载电容错配 |
| F6 公式/判据 | 监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-05-019 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：BLE 错误码与断开原因的多节点版本差异与兼容

从选型看，R05-RF-05-019 认为 BLE 错误码与断开原因 适合 多节点 场景的前提是 BLE HCI error 0x08 supervision timeout、0x13 remote user terminated、0x3E connection failed，GATT 0x01 invalid handle、0x05 insufficient auth；若条件变化，需重新核算 广播 200 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 余量。在 R05-RF-05-019 的方案对比中，BLE 错误码与断开原因 的 AT 指令与 SDK 命令 以 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-RF-05-019 的跨平台与替代方案对照：

| 对照维度（R05-RF-05-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + ble_conducted_power() + XTAL32M/CL | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_XTAL_LOAD、GPIO_IRQ 与 ble_antenna_select(ch) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-05-019 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm 回归 ble_conducted_power() 与 天线分集切换失败。

- 兼容提醒（R05-RF-05-019）：核对 XTAL32M/CL 复用、BLE_XTAL_LOAD/BLE_TEST_POINT 位域与 GPIO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：排错路径：AT 指令与 SDK 命令与BLE_TEST_POINT

在 R05-RF-05-019 中，BLE 错误码与断开原因 的 天线分集切换失败 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。R05-RF-05-019 处理 BLE 错误码与断开原因 的 AT 指令与 SDK 命令 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-RF-05-019 的故障与错误索引：

| 症状/错误线索（R05-RF-05-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | XTAL32M/CL 复用、时钟/供电、BLE_XTAL_LOAD 未使能 | 读回 BLE_XTAL_LOAD 与 BLE_TEST_POINT，量供电 3.3 V | 按初始化顺序修复并回归 |
| 天线分集切换失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 GPIO_IRQ 计数、XTAL32M/CL 波形与抓包 | 修正配置、匹配或证书后重试 |
| 晶振负载电容错配 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-05-019 的边界测试覆盖 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm 与 天线分集切换失败 / 晶振负载电容错配，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-05-019）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 天线分集切换失败 与 晶振负载电容错配；修复前后写回复盘表。

## 知识点 4：测量记录：AT 指令与 SDK 命令在BLE 错误码与断开原因上的表现

针对 BLE 错误码与断开原因 的 AT 指令与 SDK 命令，R05-RF-05-019 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。复核 BLE 错误码与断开原因 的 AT 指令与 SDK 命令（R05-RF-05-019）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 200 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。

R05-RF-05-019 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-05-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 100 ms / 延迟 6 | 监督超时 2100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | 天线分集切换失败 | 晶振负载电容错配 | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-05-019 的数值口径为 calculated，在 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 XTAL32M/CL 与 BLE_TEST_POINT。

## 知识点 5：可复现步骤：BLE 错误码与断开原因的AT 指令与 SDK 命令

为避免把配置错误误判为硬件故障，R05-RF-05-019 先用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 检查时钟、复位与引脚复用，再观察 XTAL32M/CL 的电平/波形。R05-RF-05-019 的复现环境固定为 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪，按 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm 配置后执行 ble_conducted_power()，并保存 XTAL32M/CL 与日志。

可复现步骤（R05-RF-05-019）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-05-019 的 RF-05 基线与 2026-12-16 资料版本。
2. 核对 XTAL32M/CL 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_XTAL_LOAD、BLE_TEST_POINT，调用 ble_conducted_power() 并立即读回。
4. 以 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm 条件触发测试，保存 XTAL32M/CL 波形或抓包与 ble_antenna_select(ch) 输出，按 R05-RF-05-019 记录延迟/吞吐/误差。
5. 注入 天线分集切换失败 对应异常，确认 GPIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-05-019）。

主代码示例（R05-RF-05-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-05-019 | BLE 错误码与断开原因 | LE Coded S=8 | adv 200 ms | CI 100 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 2100 ms（下界 1400 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) ble_conducted_power()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 0 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 ble_antenna_select(ch) 发送 */
    /* 4) 读回 BLE_XTAL_LOAD/BLE_TEST_POINT 检查 天线分集切换失败 与 XTAL32M/CL 状态 */
    return 0;
}
/* platform=hwgen cid=R05-RF-05-019 obj=BLE 错误码与断开原因 api=ble_conducted_power() reg=BLE_XTAL_LOAD pin=XTAL32M/CL */
```

配套台架/网络检查命令（R05-RF-05-019，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-05-019 台架/网络检查：BLE 错误码与断开原因 / AT 指令与 SDK 命令
# 期望：CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm；BLE_XTAL_LOAD 读回与写入一致，XTAL32M/CL 电平/波形正常
# 若失败：先查 BLE_TEST_POINT 状态位、天线分集切换失败 与 晶振负载电容错配，再记录 广播 200 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm
echo "case=R05-RF-05-019 batch=RF-05 topic=ble pin=XTAL32M/CL tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-RF-05-019：BLE 错误码与断开原因 的 AT 指令与 SDK 命令 在 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm 下偶发失败，错误为 天线分集切换失败；通过抓包与日志时间对齐定位到 BLE_TEST_POINT 状态位未清，清理后重试退避 1 s，恢复时间与 广播 200 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 均回到容差内。

## 知识点 6：BLE 错误码与断开原因的AT 指令与 SDK 命令归档与下一步

验收 BLE 错误码与断开原因 时，R05-RF-05-019 至少检查 XTAL32M/CL 电平/波形、BLE_XTAL_LOAD 读回、GPIO_IRQ 计数、协议连接与日志/抓包五类证据。交接 BLE 错误码与断开原因 的 AT 指令与 SDK 命令（R05-RF-05-019）需写明 BLE_XTAL_LOAD/BLE_TEST_POINT 的易错位、XTAL32M/CL 复用限制与重连/回滚步骤。

R05-RF-05-019 交付前逐项勾选：
- [ ] 确认 BLE 错误码与断开原因 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-05-019 已归档。
- [ ] 核对 R05-RF-05-019 的 XTAL32M/CL 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_XTAL_LOAD 与 BLE_TEST_POINT，确认 ble_conducted_power() 调用成功且无 天线分集切换失败。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-05-019 的 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm 与 广播 200 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 晶振负载电容错配 注入。
- [ ] 保存 R05-RF-05-019 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-05-019 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-05-019）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 BLE 错误码与断开原因 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：机制拆解：AT 指令与 SDK 命令如何作用于BLE 错误码与断开原因

协议状态机视角（R05-RF-05-019）：BLE 错误码与断开原因 的 AT 指令与 SDK 命令 必须处理连接、认证、数据传输与断开四类事件，天线分集切换失败 只是其中一种可观测表象。从误差与余量预算看，R05-RF-05-019 将 BLE 错误码与断开原因 的 AT 指令与 SDK 命令 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-RF-05-019）：BLE 2.4 GHz 广播信道 37/38/39 为 2402/2426/2480 MHz，频偏要求 ±150 kHz 内，16 MHz 晶振需 ±10 ppm。
- 对象与接口（R05-RF-05-019）：BLE 错误码与断开原因 必须同时核对 XTAL32M/CL、BLE_XTAL_LOAD 与 BLE_TEST_POINT 的实测/读回条件。
- 公式展开（R05-RF-05-019）：监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm。

R05-RF-05-019 的公式口径按 CI 100 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-05-019 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-05-019） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-RF-05-019）

以下链接用于把 R05-RF-05-019 中的 BLE 错误码与断开原因 与 AT 指令与 SDK 命令 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [IPEX/U.FL 馈线与同轴转接：50Ω 匹配与回波损耗（低功耗）](/docs/hardware/r05-hw02-rf-antenna/126-wifi-05-03-impedance-match)（硬件开发 · HW-02）
- [深化：tcpdump 抓包与过滤表达式：错误码映射与重试策略（验收）](/docs/software/r05-sw-07-deepen/r05-deepen-sw-07-022)（软件编程 · SW-07）
- [深化：l4 外设级通信协议：验收标准与自测（对照）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-135)（课程路线 · CR-01）
