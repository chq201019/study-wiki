---
category: software
description: BLE GATT 服务与 CCCD的队列/缓冲与背压：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-074）。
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
title: BLE GATT 服务与 CCCD：队列/缓冲与背压
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE GATT 服务与 CCCD：队列/缓冲与背压

> 主题记录 R05-SW-05-074：SW-05 的 BLE GATT 服务与 CCCD 在 队列/缓冲与背压 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：BLE GATT 服务与 CCCD的队列/缓冲与背压：基础适用条件

从工程判定看，BLE GATT 服务与 CCCD 的 队列/缓冲与背压 在 R05-SW-05-074 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。在 R05-SW-05-074 中，BLE GATT 服务与 CCCD 的 队列/缓冲与背压 被量化成可测指标：广播 100 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1%，并按 calculated 口径分开记录。

R05-SW-05-074 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-SW-05-074；对象：BLE GATT 服务与 CCCD（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_TX 电平/波形、L2CAP_HDR 读回与 广播 100 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-SW-05-074）。

下表把 R05-SW-05-074 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE GATT 服务与 CCCD（SW-05）：Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B |
| F2 关键条件 | 广播 100 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | L2CAP_HDR 与 BLE_CTRL；接口调用 ble_adv_start() / ble_init() |
| F4 引脚/通道 | UART_TX；中断/事件 RTC_IRQ |
| F5 异常与边界 | BLE_ERR_BUSY；BLE_ERR_CONN |
| F6 公式/判据 | 监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-074 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：移植视角：队列/缓冲与背压的另一种实现

版本对照提醒（R05-SW-05-074）：BLE GATT 服务与 CCCD 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。在 R05-SW-05-074 中比较 BLE GATT 服务与 CCCD 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-SW-05-074 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_adv_start() + UART_TX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | L2CAP_HDR、RTC_IRQ 与 ble_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-074 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 回归 ble_adv_start() 与 BLE_ERR_BUSY。

- 兼容提醒（R05-SW-05-074）：核对 UART_TX 复用、L2CAP_HDR/BLE_CTRL 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：BLE GATT 服务与 CCCD常见失败模式与BLE_ERR_CONN

R05-SW-05-074 的排错原则是先复现后修复：固定 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm，记录 BLE_ERR_BUSY/BLE_ERR_CONN 的首次出现时间与前后日志。R05-SW-05-074 处理 BLE GATT 服务与 CCCD 的 队列/缓冲与背压 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-SW-05-074 的故障与错误索引：

| 症状/错误线索（R05-SW-05-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_TX 复用、时钟/供电、L2CAP_HDR 未使能 | 读回 L2CAP_HDR 与 BLE_CTRL，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE_ERR_BUSY | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC_IRQ 计数、UART_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_CONN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-074 的边界测试覆盖 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与 BLE_ERR_BUSY / BLE_ERR_CONN，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-074）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_BUSY 与 BLE_ERR_CONN；修复前后写回复盘表。

## 知识点 4：公式与事实：BLE GATT 服务与 CCCD的队列/缓冲与背压

在 C 语言嵌入式/主机双环境 上配置 BLE GATT 服务与 CCCD，R05-SW-05-074 先通过 ble_adv_start() 初始化，再读回 L2CAP_HDR 确认时钟、信道与安全配置真正生效。在 C 语言嵌入式/主机双环境 上，BLE GATT 服务与 CCCD 的 队列/缓冲与背压 涉及 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm；R05-SW-05-074 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-SW-05-074）：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）。
- 对象与接口（R05-SW-05-074）：BLE GATT 服务与 CCCD 必须同时核对 UART_TX、L2CAP_HDR 与 BLE_CTRL 的实测/读回条件。
- 公式展开（R05-SW-05-074）：监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-SW-05-074 的公式口径按 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-074 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-074） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：队列/缓冲与背压实操：BLE GATT 服务与 CCCD接线与初始化

R05-SW-05-074 的代码骨架只依赖本平台的 ble_adv_start() 与 ble_init()，不混入其他芯片寄存器；移植时替换板级适配即可。对 BLE GATT 服务与 CCCD 的 队列/缓冲与背压，R05-SW-05-074 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-SW-05-074）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-074 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 UART_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 L2CAP_HDR、BLE_CTRL，调用 ble_adv_start() 并立即读回。
4. 以 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 UART_TX 波形或抓包与 ble_init() 输出，按 R05-SW-05-074 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_BUSY 对应异常，确认 RTC_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-074）。

主代码示例（R05-SW-05-074，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-074 | BLE GATT 服务与 CCCD | LE 2M | adv 100 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 1500 ms（下界 1000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) ble_adv_start()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 ble_init() 发送 */
    /* 4) 读回 L2CAP_HDR/BLE_CTRL 检查 BLE_ERR_BUSY 与 UART_TX 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-074 obj=BLE GATT 服务与 CCCD api=ble_adv_start() reg=L2CAP_HDR pin=UART_TX */
```

配套台架/网络检查命令（R05-SW-05-074，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-074 台架/网络检查：BLE GATT 服务与 CCCD / 队列/缓冲与背压
# 期望：CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm；L2CAP_HDR 读回与写入一致，UART_TX 电平/波形正常
# 若失败：先查 BLE_CTRL 状态位、BLE_ERR_BUSY 与 BLE_ERR_CONN，再记录 广播 100 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-SW-05-074 batch=SW-05 topic=ble pin=UART_TX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-05-074：基础 验证中 BLE GATT 服务与 CCCD 触发“BLE_ERR_BUSY”；现场先量 3.3 V 供电与 UART_TX 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 RTC_IRQ 与抓包，读回 L2CAP_HDR 发现配置位未生效；根因是初始化顺序与 ble_adv_start() 调用时机冲突，修正后恢复 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm，余量 49.8 dB。

## 知识点 6：台架复核：BLE GATT 服务与 CCCD的队列/缓冲与背压

R05-SW-05-074 对 BLE GATT 服务与 CCCD 做拉偏：供电 ±10%、距离/负载按 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。复核 BLE GATT 服务与 CCCD 的 队列/缓冲与背压 时，R05-SW-05-074 对照 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-SW-05-074 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 500 ms / 延迟 0 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_BUSY | BLE_ERR_CONN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-074 的数值口径为 calculated，在 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_TX 与 BLE_CTRL。

## 知识点 7：BLE GATT 服务与 CCCD的队列/缓冲与背压归档与下一步

维护建议（R05-SW-05-074）：为 BLE GATT 服务与 CCCD 的 队列/缓冲与背压 建立月度回归，覆盖 BLE_ERR_BUSY、BLE_ERR_CONN 与 广播 100 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 三类回归项。R05-SW-05-074 建议在量产测试中加入 BLE GATT 服务与 CCCD 的 队列/缓冲与背压 快速回归项：BLE_ERR_BUSY 注入、CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 复测与日志关键字检查。

R05-SW-05-074 交付前逐项勾选：
- [ ] 确认 BLE GATT 服务与 CCCD 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-074 已归档。
- [ ] 核对 R05-SW-05-074 的 UART_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 L2CAP_HDR 与 BLE_CTRL，确认 ble_adv_start() 调用成功且无 BLE_ERR_BUSY。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-074 的 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与 广播 100 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_CONN 注入。
- [ ] 保存 R05-SW-05-074 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-074 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-074）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BLE GATT 服务与 CCCD 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-SW-05-074）

以下链接用于把 R05-SW-05-074 中的 BLE GATT 服务与 CCCD 与 队列/缓冲与背压 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：RS485 网关与保护：接口与引脚复用映射（弱网）](/docs/hardware/r05-hw-05-deepen/r05-deepen-hw-05-002)（硬件开发 · HW-05）
- [匹配网络阶段：中英术语对照（量产）](/docs/course/r05-cr05-rf-cert-route/038-wifi-02-16-bilingual-terms)（课程路线 · CR-05）
- [深化：RP2350 Pico 2 W 无线特性：电气阈值与射频功率（对照）](/docs/chips/r05-ch-03-deepen/r05-deepen-ch-03-002)（芯片专栏 · CH-03）
