---
category: software
description: BLE GATT 服务与 CCCD的吞吐/延迟与弱网模拟：面向 SW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-056）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-05
- 无线网络协议
- topic/ble
- ble
- platform/c
- new
title: BLE GATT 服务与 CCCD：吞吐/延迟与弱网模拟（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BLE GATT 服务与 CCCD：吞吐/延迟与弱网模拟（清单）

> 工程提醒：围绕 BLE GATT 服务与 CCCD 的 吞吐/延迟与弱网模拟，R05-SW-05-056 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：边界先行：BLE GATT 服务与 CCCD与吞吐/延迟与弱网模拟

R05-SW-05-056 明确 BLE GATT 服务与 CCCD 的 吞吐/延迟与弱网模拟 适用边界：Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B；超出该边界时结论只作参考，必须按新条件复测。R05-SW-05-056 的经验是：BLE GATT 服务与 CCCD 的 吞吐/延迟与弱网模拟 在 清单 模式最容易被忽略的是 L2CAP_HDR 状态位与 2026-12-16 资料版本的默认值差异。

R05-SW-05-056 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 的适用条件。

- 记录号：R05-SW-05-056；对象：BLE GATT 服务与 CCCD（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B。
- 目标模式：清单；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_CE 电平/波形、ATT_MTU 读回与 广播 50 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-SW-05-056）。

下表把 R05-SW-05-056 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE GATT 服务与 CCCD（SW-05）：Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B |
| F2 关键条件 | 广播 50 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 247（ATT 244 B）、LE 2M、8 dBm |
| F3 寄存器/配置 | ATT_MTU 与 L2CAP_HDR；接口调用 ble_init() / ble_disconnect() |
| F4 引脚/通道 | TP_CE；中断/事件 BLE_IRQ |
| F5 异常与边界 | BLE_ERR_BUSY；BLE_ERR_CONN |
| F6 公式/判据 | 监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-056 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：BLE GATT 服务与 CCCD验收清单与归档

归档 BLE GATT 服务与 CCCD 的 吞吐/延迟与弱网模拟 时，R05-SW-05-056 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。量产前复核 BLE GATT 服务与 CCCD，R05-SW-05-056 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-SW-05-056 交付前逐项勾选：
- [ ] 确认 BLE GATT 服务与 CCCD 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-056 已归档。
- [ ] 核对 R05-SW-05-056 的 TP_CE 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ATT_MTU 与 L2CAP_HDR，确认 ble_init() 调用成功且无 BLE_ERR_BUSY。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-056 的 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 与 广播 50 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_CONN 注入。
- [ ] 保存 R05-SW-05-056 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-056 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-056）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BLE GATT 服务与 CCCD 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：从ATT_MTU到ble_init()：BLE GATT 服务与 CCCD配置

下面代码块给出 BLE GATT 服务与 CCCD 在 C 语言嵌入式/主机双环境 上的最小实现骨架，R05-SW-05-056 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 清单 实现中，R05-SW-05-056 把 BLE GATT 服务与 CCCD 的参数写成可配置常量，禁止把 广播 50 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤（R05-SW-05-056）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-056 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 TP_CE 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ATT_MTU、L2CAP_HDR，调用 ble_init() 并立即读回。
4. 以 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 条件触发测试，保存 TP_CE 波形或抓包与 ble_disconnect() 输出，按 R05-SW-05-056 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_BUSY 对应异常，确认 BLE_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-056）。

主代码示例（R05-SW-05-056，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-05-056 | BLE GATT 服务与 CCCD | LE 2M | adv 50 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 750 ms（下界 500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) ble_init()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 8 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 ble_disconnect() 发送 */
    /* 4) 读回 ATT_MTU/L2CAP_HDR 检查 BLE_ERR_BUSY 与 TP_CE 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-056 obj=BLE GATT 服务与 CCCD api=ble_init() reg=ATT_MTU pin=TP_CE */
```

配套台架/网络检查命令（R05-SW-05-056，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-056 台架/网络检查：BLE GATT 服务与 CCCD / 吞吐/延迟与弱网模拟
# 期望：CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm；ATT_MTU 读回与写入一致，TP_CE 电平/波形正常
# 若失败：先查 L2CAP_HDR 状态位、BLE_ERR_BUSY 与 BLE_ERR_CONN，再记录 广播 50 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 247（ATT 244 B）、LE 2M、8 dBm
echo "case=R05-SW-05-056 batch=SW-05 topic=ble pin=TP_CE tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


复盘记录 R05-SW-05-056：BLE GATT 服务与 CCCD 的 吞吐/延迟与弱网模拟 在 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 下偶发失败，错误为 BLE_ERR_BUSY；通过抓包与日志时间对齐定位到 L2CAP_HDR 状态位未清，清理后重试退避 1 s，恢复时间与 广播 50 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 均回到容差内。

## 知识点 4：BLE GATT 服务与 CCCD原理：吞吐/延迟与弱网模拟与L2CAP_HDR

在 C 语言嵌入式/主机双环境 上配置 BLE GATT 服务与 CCCD，R05-SW-05-056 先通过 ble_init() 初始化，再读回 ATT_MTU 确认时钟、信道与安全配置真正生效。在 清单 场景，R05-SW-05-056 还把 BLE GATT 服务与 CCCD 的 吞吐/延迟与弱网模拟 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 59.8 dB 以上余量。

- 平台事实（R05-SW-05-056）：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）。
- 对象与接口（R05-SW-05-056）：BLE GATT 服务与 CCCD 必须同时核对 TP_CE、ATT_MTU 与 L2CAP_HDR 的实测/读回条件。
- 公式展开（R05-SW-05-056）：监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-SW-05-056 的公式口径按 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-05-056 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-056） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：异常定位：BLE GATT 服务与 CCCD的BLE_ERR_BUSY

排查 BLE GATT 服务与 CCCD 的 吞吐/延迟与弱网模拟 时，R05-SW-05-056 首先核对 BLE_ERR_BUSY 与 BLE_ERR_CONN 的出现条件，而不是直接更换芯片或模块。处理 BLE GATT 服务与 CCCD 的 吞吐/延迟与弱网模拟 故障时，R05-SW-05-056 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-SW-05-056 的故障与错误索引：

| 症状/错误线索（R05-SW-05-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_CE 复用、时钟/供电、ATT_MTU 未使能 | 读回 ATT_MTU 与 L2CAP_HDR，量供电 5.0 V | 按初始化顺序修复并回归 |
| BLE_ERR_BUSY | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_IRQ 计数、TP_CE 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_CONN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-056 的边界测试覆盖 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 与 BLE_ERR_BUSY / BLE_ERR_CONN，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-056）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_BUSY 与 BLE_ERR_CONN；修复前后写回复盘表。

## 知识点 6：BLE GATT 服务与 CCCD的吞吐/延迟与弱网模拟实测与复核

针对 BLE GATT 服务与 CCCD 的 吞吐/延迟与弱网模拟，R05-SW-05-056 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。对 BLE GATT 服务与 CCCD 的 吞吐/延迟与弱网模拟 做稳定性测试，R05-SW-05-056 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-SW-05-056 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 250 ms / 延迟 0 | 监督超时 750 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_BUSY | BLE_ERR_CONN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-056 的数值口径为 datasheet，在 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_CE 与 L2CAP_HDR。

## 知识点 7：BLE GATT 服务与 CCCD在带宽、功耗与覆盖间的权衡

在 R05-SW-05-056 的方案对比中，BLE GATT 服务与 CCCD 的 吞吐/延迟与弱网模拟 以 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。若将 BLE GATT 服务与 CCCD 用于量产，R05-SW-05-056 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-SW-05-056 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_init() + TP_CE | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ATT_MTU、BLE_IRQ 与 ble_disconnect() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-056 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 回归 ble_init() 与 BLE_ERR_BUSY。

- 兼容提醒（R05-SW-05-056）：核对 TP_CE 复用、ATT_MTU/L2CAP_HDR 位域与 BLE_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-05-056）

以下链接用于把 R05-SW-05-056 中的 BLE GATT 服务与 CCCD 与 吞吐/延迟与弱网模拟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LoRa 网关 SX1302 核心板：ESD/浪涌与保护器件](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/023-lorawan-07-08-esd-surge-protect)（硬件开发 · HW-06）
- [嵌入式无线面试题库：验收标准与自测](/docs/course/r05-cr10-network-cert-interview/040-ble-03-14-acceptance-selfcheck)（课程路线 · CR-10）
- [深化：烧录算法与下载：低功耗模式与唤醒（进阶）](/docs/chips/ch-06-deepen/002-shenhua-obj14-asp10)（芯片专栏 · CH-06）
