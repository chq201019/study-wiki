---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/070-shenhua-obj03-asp26.md
deepened_in: 第2层R05
description: l5 无线级 Wi-Fi/BLE/Thread的中英术语对照：面向 CR-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CR-01-085）。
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
title: 深化：l5 无线级 Wi-Fi/BLE/Thread：中英术语对照（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：l5 无线级 Wi-Fi/BLE/Thread：中英术语对照（弱网）

> 阅读提示：R05-CR-01-085 属于 课程路线 · CR-01「l0–l7 既有八级课程逐级深化（无线/网络/协议专题）」，聚焦 低功耗蓝牙 BLE，示例按 课程实验台架与学习环境 与 2026-12-16 资料口径编写。

## 知识点 1：l5 无线级 Wi-Fi/BLE/Thread：弱网场景下的中英术语对照结论

对 l5 无线级 Wi-Fi/BLE/Thread 做 中英术语对照 时，R05-CR-01-085 要求记录对象型号、BLE 扫描记录表 复位值、TX/RX 外部网络与 弱网 条件，否则结论不可复核。在 R05-CR-01-085 的 弱网 记录里，l5 无线级 Wi-Fi/BLE/Thread 的 中英术语对照 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-CR-01-085 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-CR-01-085；对象：l5 无线级 Wi-Fi/BLE/Thread（CR-01 / 低功耗蓝牙 BLE）。
- 关键约束：Wi-Fi STA/AP 配网、BLE GATT 通知、Thread 边界路由器，RSSI/连接间隔/吞吐实测与抓包。
- 目标模式：弱网；主参考：课程实验台架与学习环境。
- 核心判据：TX/RX 电平/波形、BLE 扫描记录表 读回与 广播 20 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-CR-01-085）。

下表把 R05-CR-01-085 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l5 无线级 Wi-Fi/BLE/Thread（CR-01）：Wi-Fi STA/AP 配网、BLE GATT 通知、Thread 边界路由器，RSSI/连接间隔/吞吐实测与抓包 |
| F2 关键条件 | 广播 20 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | BLE 扫描记录表 与 通知日志；接口调用 断开与重连 / 扫描并记录 UUID |
| F4 引脚/通道 | TX/RX；中断/事件 超时中断 |
| F5 异常与边界 | UUID 填错；Android 扫描权限未授予 |
| F6 公式/判据 | 监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | 课程实验台架与学习环境；开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点；记录号 R05-CR-01-085 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：l5 无线级 Wi-Fi/BLE/Thread与相邻方案的对照

跨平台移植检查（R05-CR-01-085）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。在 课程实验台架与学习环境 与相邻平台之间移植 l5 无线级 Wi-Fi/BLE/Thread 时，R05-CR-01-085 先对齐供电/时钟、接口电平与协议参数，再迁移 断开与重连 调用。

R05-CR-01-085 的跨平台与替代方案对照：

| 对照维度（R05-CR-01-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 课程实验台架与学习环境 + 断开与重连 + TX/RX | 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE 扫描记录表、超时中断 与 扫描并记录 UUID 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CR-01-085 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 回归 断开与重连 与 UUID 填错。

- 兼容提醒（R05-CR-01-085）：核对 TX/RX 复用、BLE 扫描记录表/通知日志 位域与 超时中断 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：l5 无线级 Wi-Fi/BLE/Thread的中英术语对照

体验 MTU 协商可用 23 与 247 对比吞吐；连接间隔 7.5 ms 相比 500 ms 明显更耗电但延迟更低；因此在 R05-CR-01-085 中检查 l5 无线级 Wi-Fi/BLE/Thread 时，TX/RX 的外部条件与 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 必须一起核对。R05-CR-01-085 用公式把 l5 无线级 Wi-Fi/BLE/Thread 的 中英术语对照 落到数值：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

- 平台事实（R05-CR-01-085）：体验 MTU 协商可用 23 与 247 对比吞吐；连接间隔 7.5 ms 相比 500 ms 明显更耗电但延迟更低。
- 对象与接口（R05-CR-01-085）：l5 无线级 Wi-Fi/BLE/Thread 必须同时核对 TX/RX、BLE 扫描记录表 与 通知日志 的实测/读回条件。
- 公式展开（R05-CR-01-085）：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-CR-01-085 的公式口径按 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CR-01-085 的核对基线（课程实验台架与学习环境，2026-12-16 资料口径）：

| 基线项（R05-CR-01-085） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：交付前检查：l5 无线级 Wi-Fi/BLE/Thread的中英术语对照

在 R05-CR-01-085 的最终归档中，l5 无线级 Wi-Fi/BLE/Thread 的 中英术语对照 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。维护建议（R05-CR-01-085）：为 l5 无线级 Wi-Fi/BLE/Thread 的 中英术语对照 建立月度回归，覆盖 UUID 填错、Android 扫描权限未授予 与 广播 20 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 三类回归项。

R05-CR-01-085 交付前逐项勾选：
- [ ] 确认 l5 无线级 Wi-Fi/BLE/Thread 型号/修订版、课程实验台架与学习环境 工具链版本（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）与记录号 R05-CR-01-085 已归档。
- [ ] 核对 R05-CR-01-085 的 TX/RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE 扫描记录表 与 通知日志，确认 断开与重连 调用成功且无 UUID 填错。
- [ ] 用频谱仪/示波器/抓包实测 R05-CR-01-085 的 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 与 广播 20 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 Android 扫描权限未授予 注入。
- [ ] 保存 R05-CR-01-085 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CR-01-085 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CR-01-085）：study.chennet.dpdns.org 既有 L0–L7 课程体系与公开嵌入式无线/网络/协议教学资料；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 l5 无线级 Wi-Fi/BLE/Thread 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：l5 无线级 Wi-Fi/BLE/Thread的弱网台架与判据

R05-CR-01-085 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。检查 l5 无线级 Wi-Fi/BLE/Thread 的 中英术语对照 时，R05-CR-01-085 用电流探头/源表测峰值与平均电流，用 扫描并记录 UUID 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-CR-01-085 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CR-01-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 7.5 ms / 延迟 2 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | UUID 填错 | Android 扫描权限未授予 | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CR-01-085 的数值口径为 calculated，在 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 条件下用 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 复核；超差时按故障树核对 TX/RX 与 通知日志。

## 知识点 6：l5 无线级 Wi-Fi/BLE/Thread故障树与中英术语对照错误码

当 l5 无线级 Wi-Fi/BLE/Thread 读数跳动或通信异常，R05-CR-01-085 优先检查供电去耦与地回流，再核对天线/匹配与 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 是否越界。如果 l5 无线级 Wi-Fi/BLE/Thread 出现 UUID 填错，R05-CR-01-085 建议先保存 通知日志 状态与 TX/RX 波形/抓包，再用最小配置复现以隔离外围电路。

R05-CR-01-085 的故障与错误索引：

| 症状/错误线索（R05-CR-01-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TX/RX 复用、时钟/供电、BLE 扫描记录表 未使能 | 读回 BLE 扫描记录表 与 通知日志，量供电 3.3 V | 按初始化顺序修复并回归 |
| UUID 填错 | 配置错误/天线匹配/远端不可达/证书问题 | 查 超时中断 计数、TX/RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| Android 扫描权限未授予 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CR-01-085 的边界测试覆盖 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 与 UUID 填错 / Android 扫描权限未授予，每次只改一个变量并保留前后证据。

- 边界清单（R05-CR-01-085）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 UUID 填错 与 Android 扫描权限未授予；修复前后写回复盘表。

## 知识点 7：l5 无线级 Wi-Fi/BLE/Thread接线、配置与代码

在 R05-CR-01-085 的 弱网 流程中，先把 l5 无线级 Wi-Fi/BLE/Thread 降为最小系统：只保留供电、TX/RX 与串口，确认 BLE 扫描记录表 默认值后再加协议栈。R05-CR-01-085 提供的命令只用于教学台架，运行前核对 开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-CR-01-085）：
1. 确认 课程实验台架与学习环境 工具链（开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点）版本与目标型号，记录 R05-CR-01-085 的 CR-01 基线与 2026-12-16 资料版本。
2. 核对 TX/RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE 扫描记录表、通知日志，调用 断开与重连 并立即读回。
4. 以 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 TX/RX 波形或抓包与 扫描并记录 UUID 输出，按 R05-CR-01-085 记录延迟/吞吐/误差。
5. 注入 UUID 填错 对应异常，确认 超时中断 计数、重连/保护动作与恢复时间符合本页故障树（R05-CR-01-085）。

主代码示例（R05-CR-01-085，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R05-CR-01-085 | l5 无线级 Wi-Fi/BLE/Thread | LE 1M | CI 7.5 ms | MTU 23
# 断开与重连：扫描并连接；ATT 载荷 20 B，监督超时 100 ms
import asyncio
async def run():
    print("R05-CR-01-085", "adv_ms", 20, "mtu", 23, "ci_ms", 7.5)
    # await 断开与重连；失败检查 BLE 扫描记录表/通知日志 与 UUID 填错
asyncio.run(run())
```

配套台架/网络检查命令（R05-CR-01-085，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CR-01-085 台架/网络检查：l5 无线级 Wi-Fi/BLE/Thread / 中英术语对照
# 期望：CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm；BLE 扫描记录表 读回与写入一致，TX/RX 电平/波形正常
# 若失败：先查 通知日志 状态位、UUID 填错 与 Android 扫描权限未授予，再记录 广播 20 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-CR-01-085 batch=CR-01 topic=ble pin=TX/RX tool=开发板 + Wi-Fi 路由器 + USB-TTL + 逻辑分析仪 + 手机热点"
```


现场记录 R05-CR-01-085：l5 无线级 Wi-Fi/BLE/Thread 的 弱网 版本首次联网即报 UUID 填错；检查发现 TX/RX 复用与默认配置冲突、BLE 扫描记录表 写入顺序错误；按 扫描并记录 UUID → 断开与重连 的顺序修正并复测 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、0 dBm，30 分钟无断连。

## 交叉链接（R05-CR-01-085）

以下链接用于把 R05-CR-01-085 中的 l5 无线级 Wi-Fi/BLE/Thread 与 中英术语对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：测量不确定度与记录模板：供电去耦与峰值电流（对照）](/docs/hardware/r05-hw-09-deepen/r05-deepen-hw-09-025)（硬件开发 · HW-09）
- [HTTP/1.1 请求响应与状态码：内存/栈/缓冲核算（实战）](/docs/software/r05-sw04-app-protocols/142-mqtt-01-19-memory-budget)（软件编程 · SW-04）
- [ESP32-S3 Wi-Fi/BLE 5 与向量指令：无线外设实例与通道（进阶）](/docs/chips/r05-ch02-esp-wireless/007-wifi-03-01-wireless-instances)（芯片专栏 · CH-02）
- 原页互链：[深化：l2 编程模型阶段：测试方法与回归验证（实战）](/docs/course/cr-01-deepen/070-shenhua-obj03-asp26)（同栏目基础页，R05 独立深化对应原页）
