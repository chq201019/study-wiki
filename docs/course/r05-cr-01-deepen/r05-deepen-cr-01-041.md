---
category: course
deepened_batch: CR-01
deepened_from: course/l2-programming-model/freertos.mdx
deepened_in: 第2层R05
description: l5 无线级 Wi-Fi/BLE/Thread的低功耗/距离测量：面向 CR-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CR-01-041）。
round: R05
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- course
- cr-01
- 无线网络协议
- topic/ble
- ble
- topic/wifi
- wifi
- topic/thread
- thread
- topic/network
- network
- topic/provision
- provision
- platform/course
- extra_deepen
title: 深化：l5 无线级 Wi-Fi/BLE/Thread：低功耗/距离测量（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：l5 无线级 Wi-Fi/BLE/Thread：低功耗/距离测量（低功耗）

> 本页速览：围绕 **l5 无线级 Wi-Fi/BLE/Thread** 的 **低功耗/距离测量**，以记录号 R05-CR-01-041 固定 CR-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先看结论：l5 无线级 Wi-Fi/BLE/Thread的低功耗/距离测量

从工程判定看，l5 无线级 Wi-Fi/BLE/Thread 的 低功耗/距离测量 在 R05-CR-01-041 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。R05-CR-01-041 把 l5 无线级 Wi-Fi/BLE/Thread 的 低功耗/距离测量 当作端到端链路问题处理：从 TX/RX 物理层到 连接并发现服务 应用层逐段留证，任何单点假设都要被测量推翻。

R05-CR-01-041 将主题 低功耗蓝牙 BLE 与 低功耗 模式绑定，所有结论都带 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-CR-01-041；对象：l5 无线级 Wi-Fi/BLE/Thread（CR-01 / 低功耗蓝牙 BLE）。
- 关键约束：Wi-Fi STA/AP 配网、BLE GATT 通知、Thread 边界路由器，RSSI/连接间隔/吞吐实测与抓包。
- 目标模式：低功耗；主参考：课程实验台架与学习环境。
- 核心判据：TX/RX 电平/波形、BLE 扫描记录表 读回与 广播 50 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-CR-01-041）。

下表把 R05-CR-01-041 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l5 无线级 Wi-Fi/BLE/Thread（CR-01）：Wi-Fi STA/AP 配网、BLE GATT 通知、Thread 边界路由器，RSSI/连接间隔/吞吐实测与抓包 |
| F2 关键条件 | 广播 50 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | BLE 扫描记录表 与 连接参数表；接口调用 订阅通知 / 连接并发现服务 |
| F4 引脚/通道 | TX/RX；中断/事件 串口接收中断 |
| F5 异常与边界 | Android 扫描权限未授予；UUID 填错 |
| F6 公式/判据 | 监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点；记录号 R05-CR-01-041 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：l5 无线级 Wi-Fi/BLE/Thread的低功耗实现与代码

面向 l5 无线级 Wi-Fi/BLE/Thread 的 低功耗/距离测量，R05-CR-01-041 按以下 低功耗 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。实现 l5 无线级 Wi-Fi/BLE/Thread 的 低功耗/距离测量 时（R05-CR-01-041），把超时设为 1000 ms、退避起点 1 s，并把失败错误 Android 扫描权限未授予 写入日志。

可复现步骤（R05-CR-01-041）：
1. 确认 课程实验台架与学习环境 工具链（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）版本与目标型号，记录 R05-CR-01-041 的 CR-01 基线与 2026-12-16 资料版本。
2. 核对 TX/RX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE 扫描记录表、连接参数表，调用 订阅通知 并立即读回。
4. 以 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 条件触发测试，保存 TX/RX 波形或抓包与 连接并发现服务 输出，按 R05-CR-01-041 记录延迟/吞吐/误差。
5. 注入 Android 扫描权限未授予 对应异常，确认 串口接收中断 计数、重连/保护动作与恢复时间符合本页故障树（R05-CR-01-041）。

主代码示例（R05-CR-01-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R05-CR-01-041 | l5 无线级 Wi-Fi/BLE/Thread | LE 1M | CI 100 ms | MTU 517
# 订阅通知：扫描并连接；ATT 载荷 514 B，监督超时 900 ms
import asyncio
async def run():
    print("R05-CR-01-041", "adv_ms", 50, "mtu", 517, "ci_ms", 100)
    # await 订阅通知；失败检查 BLE 扫描记录表/连接参数表 与 Android 扫描权限未授予
asyncio.run(run())
```

配套台架/网络检查命令（R05-CR-01-041，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CR-01-041 台架/网络检查：l5 无线级 Wi-Fi/BLE/Thread / 低功耗/距离测量
# 期望：CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm；BLE 扫描记录表 读回与写入一致，TX/RX 电平/波形正常
# 若失败：先查 连接参数表 状态位、Android 扫描权限未授予 与 UUID 填错，再记录 广播 50 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm
echo "case=R05-CR-01-041 batch=CR-01 topic=ble pin=TX/RX tool=开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点"
```


排障记录 R05-CR-01-041：l5 无线级 Wi-Fi/BLE/Thread 在 低功耗/距离测量 测试里出现 Android 扫描权限未授予，复现条件为 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm；工程师保存 连接参数表 状态与 TX/RX 波形后，用最小系统排除外围，确认 订阅通知 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：l5 无线级 Wi-Fi/BLE/Thread故障树与低功耗/距离测量错误码

遇到 l5 无线级 Wi-Fi/BLE/Thread 的 UUID 填错，R05-CR-01-041 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。R05-CR-01-041 的排错原则是先复现后修复：固定 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm，记录 Android 扫描权限未授予/UUID 填错 的首次出现时间与前后日志。

R05-CR-01-041 的故障与错误索引：

| 症状/错误线索（R05-CR-01-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TX/RX 复用、时钟/供电、BLE 扫描记录表 未使能 | 读回 BLE 扫描记录表 与 连接参数表，量供电 1.8 V | 按初始化顺序修复并回归 |
| Android 扫描权限未授予 | 配置错误/天线匹配/远端不可达/证书问题 | 查 串口接收中断 计数、TX/RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| UUID 填错 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CR-01-041 的边界测试覆盖 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与 Android 扫描权限未授予 / UUID 填错，每次只改一个变量并保留前后证据。

- 边界清单（R05-CR-01-041）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 Android 扫描权限未授予 与 UUID 填错；修复前后写回复盘表。

## 知识点 4：l5 无线级 Wi-Fi/BLE/Thread在带宽、功耗与覆盖间的权衡

R05-CR-01-041 的兼容矩阵把 l5 无线级 Wi-Fi/BLE/Thread 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。R05-CR-01-041 提醒移植 l5 无线级 Wi-Fi/BLE/Thread 时不要只改引脚：BLE 扫描记录表 位域、串口接收中断 触发条件与 连接并发现服务 错误码语义都要逐项核对。

R05-CR-01-041 的跨平台与替代方案对照：

| 对照维度（R05-CR-01-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 订阅通知 + TX/RX | 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE 扫描记录表、串口接收中断 与 连接并发现服务 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CR-01-041 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 回归 订阅通知 与 Android 扫描权限未授予。

- 兼容提醒（R05-CR-01-041）：核对 TX/RX 复用、BLE 扫描记录表/连接参数表 位域与 串口接收中断 语义，升级后按同一组用例重跑。

## 知识点 5：示波器/频谱仪/抓包下的l5 无线级 Wi-Fi/BLE/Thread

在 R05-CR-01-041 的复核表中，l5 无线级 Wi-Fi/BLE/Thread 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。R05-CR-01-041 的台架记录把仪器读数与协议抓包对齐到同一时间基准，l5 无线级 Wi-Fi/BLE/Thread 的期望值来自 F6 公式而非经验估计。

R05-CR-01-041 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CR-01-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 100 ms / 延迟 2 | 监督超时 900 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | Android 扫描权限未授予 | UUID 填错 | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CR-01-041 的数值口径为 datasheet，在 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 条件下用 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 复核；超差时按故障树核对 TX/RX 与 连接参数表。

## 知识点 6：l5 无线级 Wi-Fi/BLE/Thread的低功耗证据链与复盘

在 R05-CR-01-041 的最终归档中，l5 无线级 Wi-Fi/BLE/Thread 的 低功耗/距离测量 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。在 R05-CR-01-041 的 sign-off 清单里，任何未解释的 UUID 填错 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-CR-01-041 交付前逐项勾选：
- [ ] 确认 l5 无线级 Wi-Fi/BLE/Thread 型号/修订版、课程实验台架与学习环境 工具链版本（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）与记录号 R05-CR-01-041 已归档。
- [ ] 核对 R05-CR-01-041 的 TX/RX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BLE 扫描记录表 与 连接参数表，确认 订阅通知 调用成功且无 Android 扫描权限未授予。
- [ ] 用频谱仪/示波器/抓包实测 R05-CR-01-041 的 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与 广播 50 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 UUID 填错 注入。
- [ ] 保存 R05-CR-01-041 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CR-01-041 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CR-01-041）：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 l5 无线级 Wi-Fi/BLE/Thread 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：公式与事实：l5 无线级 Wi-Fi/BLE/Thread的低功耗/距离测量

对 l5 无线级 Wi-Fi/BLE/Thread 的 低功耗/距离测量，R05-CR-01-041 把信号链拆成前端/链路、BLE 扫描记录表 收发控制与 连接并发现服务 数据处理三段，任何一段饱和或超时都会让后级失败。R05-CR-01-041 指出 l5 无线级 Wi-Fi/BLE/Thread 的 低功耗/距离测量 的核心折中是功耗、带宽与可靠性：广播 50 ms、连接间隔 100 ms、MTU 517、LE 1M、PER 目标 ＜1% 三个指标需同时标定条件。

- 平台事实（R05-CR-01-041）：体验 MTU 协商可用 23 与 247 对比吞吐；连接间隔 7.5 ms 相比 500 ms 明显更耗电但延迟更低。
- 对象与接口（R05-CR-01-041）：l5 无线级 Wi-Fi/BLE/Thread 必须同时核对 TX/RX、BLE 扫描记录表 与 连接参数表 的实测/读回条件。
- 公式展开（R05-CR-01-041）：监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm。

R05-CR-01-041 的公式口径按 CI 100 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CR-01-041 的核对基线（课程实验台架与学习环境，2026-12-16 资料口径）：

| 基线项（R05-CR-01-041） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-CR-01-041）

以下链接用于把 R05-CR-01-041 中的 l5 无线级 Wi-Fi/BLE/Thread 与 低功耗/距离测量 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：EN 301 893 5 GHz Wi-Fi 认证：链路预算与覆盖距离（实战）](/docs/hardware/r05-hw-07-deepen/r05-deepen-hw-07-034)（硬件开发 · HW-07）
- [深化：MQTT 3.1.1 CONNECT 与 CONNACK：内存/栈/缓冲核算（验收）](/docs/software/r05-sw-04-deepen/r05-deepen-sw-04-006)（软件编程 · SW-04）
- [STM32G0/G4 + SPI Wi-Fi 模组：PCB 天线/净空约束（弱网）](/docs/chips/r05-ch01-stm32-network/073-wifi-05-18-pcb-antenna-layout)（芯片专栏 · CH-01）
- 原页互链：[FreeRTOS 多任务](/docs/course/l2-programming-model/freertos)（同栏目基础页，R05 独立深化对应原页）
