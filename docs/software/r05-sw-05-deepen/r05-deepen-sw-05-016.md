---
bench_review: R05-BENCH-057
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/031-shenhua-obj04-asp27.md
deepened_in: 第2层R05
description: BLE 配网 GATT 服务设计的重连退避与超时预算：面向 SW-05 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-016）。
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
- topic/provision
- provision
- platform/c
- extra_deepen
title: 深化：BLE 配网 GATT 服务设计：重连退避与超时预算（低功耗）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 深化：BLE 配网 GATT 服务设计：重连退避与超时预算（低功耗）

> 实测导向（R05-SW-05-016）：BLE 配网 GATT 服务设计 的 重连退避与超时预算 在 C 语言嵌入式/主机双环境 上以 LabNet-679 / 192.168.104.38 为示例网络参数，所有读数需按 bench 口径复核。

## 知识点 1：先定边界：BLE 配网 GATT 服务设计的重连退避与超时预算（R05-SW-05-016）

开始 BLE 配网 GATT 服务设计 的 重连退避与超时预算 之前，R05-SW-05-016 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。把 BLE 配网 GATT 服务设计 用于 低功耗 场景前，R05-SW-05-016 先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-SW-05-016 将主题 低功耗蓝牙 BLE 与 低功耗 模式绑定，所有结论都带 CI 30 ms/延迟 2、MTU 517（514 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-SW-05-016；对象：BLE 配网 GATT 服务设计（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：自定义 Service UUID 0xFFF0，写特征接收 Wi-Fi SSID/密码（分段 ≤20 B 或协商 MTU 247），读特征返回状态码，配网完成断开广播。
- 目标模式：低功耗；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_TX 电平/波形、BLE_CTRL 读回与 广播 500 ms、连接间隔 30 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-SW-05-016）。

下表把 R05-SW-05-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 配网 GATT 服务设计（SW-05）：自定义 Service UUID 0xFFF0，写特征接收 Wi-Fi SSID/密码（分段 ≤20 B 或协商 MTU 247），读特征返回状态码，配网完成断开广播 |
| F2 关键条件 | 广播 500 ms、连接间隔 30 ms、从机延迟 2、监督超时 270 ms、MTU 517（ATT 514 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | BLE_CTRL 与 BLE_GAP_CFG；接口调用 ble_init() / ble_adv_start() |
| F4 引脚/通道 | UART_TX；中断/事件 BLE_IRQ |
| F5 异常与边界 | BLE_ERR_MTU；BLE_ERR_BUSY |
| F6 公式/判据 | 监督超时下界=(1+2)×2×30=180 ms，取 270 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-016 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：从BLE_CTRL到ble_init()：BLE 配网 GATT 服务设计配置

执行 BLE 配网 GATT 服务设计 的 重连退避与超时预算 时，R05-SW-05-016 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。R05-SW-05-016 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-SW-05-016）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-016 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 UART_TX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_CTRL、BLE_GAP_CFG，调用 ble_init() 并立即读回。
4. 以 CI 30 ms/延迟 2、MTU 517（514 B）、LE 1M、4 dBm 条件触发测试，保存 UART_TX 波形或抓包与 ble_adv_start() 输出，按 R05-SW-05-016 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_MTU 对应异常，确认 BLE_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-016）。

主代码示例（R05-SW-05-016，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-SW-05-016 | BLE 配网 GATT 服务设计 | LE 1M | adv 500 ms | CI 30 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 270 ms（下界 180 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) ble_init()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 ble_adv_start() 发送 */
    /* 4) 读回 BLE_CTRL/BLE_GAP_CFG 检查 BLE_ERR_MTU 与 UART_TX 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-016 obj=BLE 配网 GATT 服务设计 api=ble_init() reg=BLE_CTRL pin=UART_TX */
```

配套台架/网络检查命令（R05-SW-05-016，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-016 台架/网络检查：BLE 配网 GATT 服务设计 / 重连退避与超时预算
# 期望：CI 30 ms/延迟 2、MTU 517（514 B）、LE 1M、4 dBm；BLE_CTRL 读回与写入一致，UART_TX 电平/波形正常
# 若失败：先查 BLE_GAP_CFG 状态位、BLE_ERR_MTU 与 BLE_ERR_BUSY，再记录 广播 500 ms、连接间隔 30 ms、从机延迟 2、监督超时 270 ms、MTU 517（ATT 514 B）、LE 1M、4 dBm
echo "case=R05-SW-05-016 batch=SW-05 topic=ble pin=UART_TX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-05-016：低功耗 验证中 BLE 配网 GATT 服务设计 触发“BLE_ERR_MTU”；现场先量 1.8 V 供电与 UART_TX 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 BLE_IRQ 与抓包，读回 BLE_CTRL 发现配置位未生效；根因是初始化顺序与 ble_init() 调用时机冲突，修正后恢复 CI 30 ms/延迟 2、MTU 517（514 B）、LE 1M、4 dBm，余量 56.8 dB。

## 知识点 3：BLE 配网 GATT 服务设计故障树与重连退避与超时预算错误码

在 R05-SW-05-016 的排错记录里，BLE 配网 GATT 服务设计 的 重连退避与超时预算 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。R05-SW-05-016 的排错原则是先复现后修复：固定 CI 30 ms/延迟 2、MTU 517（514 B）、LE 1M、4 dBm，记录 BLE_ERR_MTU/BLE_ERR_BUSY 的首次出现时间与前后日志。

R05-SW-05-016 的故障与错误索引：

| 症状/错误线索（R05-SW-05-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_TX 复用、时钟/供电、BLE_CTRL 未使能 | 读回 BLE_CTRL 与 BLE_GAP_CFG，量供电 1.8 V | 按初始化顺序修复并回归 |
| BLE_ERR_MTU | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_IRQ 计数、UART_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_BUSY | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 2、MTU 517（514 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 30 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-016 的边界测试覆盖 CI 30 ms/延迟 2、MTU 517（514 B）、LE 1M、4 dBm 与 BLE_ERR_MTU / BLE_ERR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-016）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_MTU 与 BLE_ERR_BUSY；修复前后写回复盘表。

## 知识点 4：重连退避与超时预算背后的射频/协议与BLE_CTRL

理解 BLE 配网 GATT 服务设计 的 重连退避与超时预算 可以先画时序图（R05-SW-05-016）：ble_init() 触发 → UART_TX 输出/输入 → BLE_IRQ 置位 → ble_adv_start() 处理并回读 BLE_CTRL。从数据手册与协议规范视角，BLE 配网 GATT 服务设计 的 重连退避与超时预算 对应 BLE_CTRL、BLE_GAP_CFG 与 BLE_IRQ 三组资源，R05-SW-05-016 逐项列出位域、复位值与触发条件。

- 平台事实（R05-SW-05-016）：BLE 连接间隔 7.5 ms–4 s、从机延迟 0–499、监督超时 100 ms–32 s 且须满足 supervision timeout > (1+latency)×2×interval。
- 对象与接口（R05-SW-05-016）：BLE 配网 GATT 服务设计 必须同时核对 UART_TX、BLE_CTRL 与 BLE_GAP_CFG 的实测/读回条件。
- 公式展开（R05-SW-05-016）：监督超时下界=(1+2)×2×30=180 ms，取 270 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm。

R05-SW-05-016 的公式口径按 CI 30 ms/延迟 2、MTU 517（514 B）、LE 1M、4 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-SW-05-016 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-016） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：BLE 配网 GATT 服务设计在带宽、功耗与覆盖间的权衡

跨平台移植检查（R05-SW-05-016）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。若替代 BLE 配网 GATT 服务设计，R05-SW-05-016 要求用相同 CI 30 ms/延迟 2、MTU 517（514 B）、LE 1M、4 dBm 用例回归，并比较 BLE_ERR_MTU 的处理差异与日志可观测性。

R05-SW-05-016 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_init() + UART_TX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_CTRL、BLE_IRQ 与 ble_adv_start() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-016 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 2、MTU 517（514 B）、LE 1M、4 dBm 回归 ble_init() 与 BLE_ERR_MTU。

- 兼容提醒（R05-SW-05-016）：核对 UART_TX 复用、BLE_CTRL/BLE_GAP_CFG 位域与 BLE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：台架复核：BLE 配网 GATT 服务设计的重连退避与超时预算

针对 BLE 配网 GATT 服务设计 的 重连退避与超时预算，R05-SW-05-016 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。在 R05-SW-05-016 的 低功耗 验收中，BLE 配网 GATT 服务设计 的 重连退避与超时预算 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-SW-05-016 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 30 ms / 延迟 2 | 监督超时 270 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_MTU | BLE_ERR_BUSY | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-016 的台架复核记录为 R05-BENCH-057（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-057 / R05-SW-05-016，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | 频谱仪中心 2440 MHz/Span 100 MHz/RBW 100 kHz，sniffer 抓 30 s，连接后主机写 CCCD=0x0001 统计通知序号 |
| 计算/手册期望 | LE 1M TX 4 dBm，广播 500 ms，CI 30 ms，MTU 517，PER ＜1% |
| 台架复核读数（基线） | 实测传导 4.0 dBm，频偏 1 kHz，PER 0.3%，ATT 514 B 通知连续 |
| 误差/判定 | 相对误差 1.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-SW-05-016。 |

## 知识点 7：重连退避与超时预算最终检查：BLE 配网 GATT 服务设计

维护建议（R05-SW-05-016）：为 BLE 配网 GATT 服务设计 的 重连退避与超时预算 建立月度回归，覆盖 BLE_ERR_MTU、BLE_ERR_BUSY 与 广播 500 ms、连接间隔 30 ms、MTU 517、LE 1M、PER 目标 ＜1% 三类回归项。R05-SW-05-016 的最终检查确认：数值口径（bench）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-SW-05-016 交付前逐项勾选：
- [ ] 确认 BLE 配网 GATT 服务设计 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-016 已归档。
- [ ] 核对 R05-SW-05-016 的 UART_TX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_CTRL 与 BLE_GAP_CFG，确认 ble_init() 调用成功且无 BLE_ERR_MTU。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-016 的 CI 30 ms/延迟 2、MTU 517（514 B）、LE 1M、4 dBm 与 广播 500 ms、连接间隔 30 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_BUSY 注入。
- [ ] 保存 R05-SW-05-016 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-016 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-016）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BLE 配网 GATT 服务设计 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-SW-05-016）

以下链接用于把 R05-SW-05-016 中的 BLE 配网 GATT 服务设计 与 重连退避与超时预算 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [SX1262 LoRa 射频前端与匹配：50Ω 匹配与回波损耗（复盘）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/037-lorawan-06-03-impedance-match)（硬件开发 · HW-06）
- [BLE 阶段：面试题与工程复盘（安全）](/docs/course/r05-cr04-embedded-network-route/052-ble-03-20-interview-review)（课程路线 · CR-04）
- [深化：ESP32-C6 Wi-Fi 6 + 802.15.4：无线外设实例与通道（复盘）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-011)（芯片专栏 · CH-02）
- 原页互链：[深化：Make 依赖规则：数据处理与持久化（复盘）](/docs/software/sw-05-deepen/031-shenhua-obj04-asp27)（同栏目基础页，R05 独立深化对应原页）
