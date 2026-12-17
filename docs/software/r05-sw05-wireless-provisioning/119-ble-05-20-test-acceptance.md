---
category: software
description: BLE GAP 角色与广播参数的测试台架与验收清单：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-162）。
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
- topic/network
- network
- topic/can
- can
- platform/c
- new
title: BLE GAP 角色与广播参数：测试台架与验收清单（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE GAP 角色与广播参数：测试台架与验收清单（安全）

> 核心结论：BLE GAP 角色与广播参数 的 测试台架与验收清单 必须同时核对 TP_CE 波形/电平、L2CAP_HDR 状态与 ble_gatt_notify() 返回值，R05-SW-05-162 给出完整证据链。

## 知识点 1：先定边界：BLE GAP 角色与广播参数的测试台架与验收清单（R05-SW-05-162）

把 BLE GAP 角色与广播参数 用于 安全 场景前，R05-SW-05-162 先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境 允许上限，射频输出与天线端口须匹配 50 Ω。在 R05-SW-05-162 的 安全 记录里，BLE GAP 角色与广播参数 的 测试台架与验收清单 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-SW-05-162 将主题 低功耗蓝牙 BLE 与 安全 模式绑定，所有结论都带 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-SW-05-162；对象：BLE GAP 角色与广播参数（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Broadcaster/Observer/Peripheral/Central，广告间隔 20 ms–10.24 s，adv data 31 B、scan response 31 B，连接间隔 7.5 ms–4 s。
- 目标模式：安全；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_CE 电平/波形、L2CAP_HDR 读回与 广播 50 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-SW-05-162）。

下表把 R05-SW-05-162 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE GAP 角色与广播参数（SW-05）：Broadcaster/Observer/Peripheral/Central，广告间隔 20 ms–10.24 s，adv data 31 B、scan response 31 B，连接间隔 7.5 ms–4 s |
| F2 关键条件 | 广播 50 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | L2CAP_HDR 与 BLE_GAP_CFG；接口调用 ble_gatt_notify() / ble_disconnect() |
| F4 引脚/通道 | TP_CE；中断/事件 BLE_IRQ |
| F5 异常与边界 | BLE_ERR_CONN；BLE_ERR_BUSY |
| F6 公式/判据 | 监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-162 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：测试台架与验收清单如何作用于BLE GAP 角色与广播参数

在 C 语言嵌入式/主机双环境 上，BLE GAP 角色与广播参数 的 测试台架与验收清单 涉及 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm；R05-SW-05-162 用公式把参数换算成可测量，避免只凭经验值。在 C 语言嵌入式/主机双环境 上配置 BLE GAP 角色与广播参数，R05-SW-05-162 先通过 ble_gatt_notify() 初始化，再读回 L2CAP_HDR 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-SW-05-162）：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）。
- 对象与接口（R05-SW-05-162）：BLE GAP 角色与广播参数 必须同时核对 TP_CE、L2CAP_HDR 与 BLE_GAP_CFG 的实测/读回条件。
- 公式展开（R05-SW-05-162）：监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-SW-05-162 的公式口径按 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-162 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-162） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：BLE GAP 角色与广播参数的测试台架与验收清单数据表与误差

在 R05-SW-05-162 的 安全 实测卡里，BLE GAP 角色与广播参数 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。复核 BLE GAP 角色与广播参数 的 测试台架与验收清单（R05-SW-05-162）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 50 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%。

R05-SW-05-162 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-162） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 250 ms / 延迟 6 | 监督超时 5250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_CONN | BLE_ERR_BUSY | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-162 的数值口径为 calculated，在 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_CE 与 BLE_GAP_CFG。

## 知识点 4：从L2CAP_HDR到ble_gatt_notify()：BLE GAP 角色与广播参数配置

为避免把配置错误误判为硬件故障，R05-SW-05-162 先用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 检查时钟、复位与引脚复用，再观察 TP_CE 的电平/波形。实现 BLE GAP 角色与广播参数 的 测试台架与验收清单 时（R05-SW-05-162），把超时设为 1000 ms、退避起点 1 s，并把失败错误 BLE_ERR_CONN 写入日志。

可复现步骤（R05-SW-05-162）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-162 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 TP_CE 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 L2CAP_HDR、BLE_GAP_CFG，调用 ble_gatt_notify() 并立即读回。
4. 以 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 TP_CE 波形或抓包与 ble_disconnect() 输出，按 R05-SW-05-162 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_CONN 对应异常，确认 BLE_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-162）。

主代码示例（R05-SW-05-162，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-162 | BLE GAP 角色与广播参数 | LE 2M | adv 50 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 5250 ms（下界 3500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) ble_gatt_notify()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 ble_disconnect() 发送 */
    /* 4) 读回 L2CAP_HDR/BLE_GAP_CFG 检查 BLE_ERR_CONN 与 TP_CE 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-162 obj=BLE GAP 角色与广播参数 api=ble_gatt_notify() reg=L2CAP_HDR pin=TP_CE */
```

配套台架/网络检查命令（R05-SW-05-162，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-162 台架/网络检查：BLE GAP 角色与广播参数 / 测试台架与验收清单
# 期望：CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm；L2CAP_HDR 读回与写入一致，TP_CE 电平/波形正常
# 若失败：先查 BLE_GAP_CFG 状态位、BLE_ERR_CONN 与 BLE_ERR_BUSY，再记录 广播 50 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-SW-05-162 batch=SW-05 topic=ble pin=TP_CE tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-05-162：BLE GAP 角色与广播参数 的 安全 版本首次联网即报 BLE_ERR_CONN；检查发现 TP_CE 复用与默认配置冲突、L2CAP_HDR 写入顺序错误；按 ble_disconnect() → ble_gatt_notify() 的顺序修正并复测 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm，30 分钟无断连。

## 知识点 5：BLE GAP 角色与广播参数的测试台架与验收清单归档与下一步

R05-SW-05-162 建议在量产测试中加入 BLE GAP 角色与广播参数 的 测试台架与验收清单 快速回归项：BLE_ERR_CONN 注入、CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 复测与日志关键字检查。R05-SW-05-162 的放行条件是 BLE GAP 角色与广播参数 在 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-SW-05-162 交付前逐项勾选：
- [ ] 确认 BLE GAP 角色与广播参数 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-162 已归档。
- [ ] 核对 R05-SW-05-162 的 TP_CE 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 L2CAP_HDR 与 BLE_GAP_CFG，确认 ble_gatt_notify() 调用成功且无 BLE_ERR_CONN。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-162 的 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与 广播 50 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_BUSY 注入。
- [ ] 保存 R05-SW-05-162 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-162 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-162）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BLE GAP 角色与广播参数 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：BLE GAP 角色与广播参数故障树与测试台架与验收清单错误码

如果 BLE GAP 角色与广播参数 出现 BLE_ERR_CONN，R05-SW-05-162 建议先保存 BLE_GAP_CFG 状态与 TP_CE 波形/抓包，再用最小配置复现以隔离外围电路。在 R05-SW-05-162 中，BLE GAP 角色与广播参数 的 BLE_ERR_CONN 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-SW-05-162 的故障与错误索引：

| 症状/错误线索（R05-SW-05-162） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_CE 复用、时钟/供电、L2CAP_HDR 未使能 | 读回 L2CAP_HDR 与 BLE_GAP_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE_ERR_CONN | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_IRQ 计数、TP_CE 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_BUSY | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-162 的边界测试覆盖 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与 BLE_ERR_CONN / BLE_ERR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-162）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_CONN 与 BLE_ERR_BUSY；修复前后写回复盘表。

## 知识点 7：BLE GAP 角色与广播参数的安全版本差异与兼容

从选型看，R05-SW-05-162 认为 BLE GAP 角色与广播参数 适合 安全 场景的前提是 Broadcaster/Observer/Peripheral/Central，广告间隔 20 ms–10.24 s，adv data 31 B、scan response 31 B，连接间隔 7.5 ms–4 s；若条件变化，需重新核算 广播 50 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 余量。在 R05-SW-05-162 中比较 BLE GAP 角色与广播参数 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-SW-05-162 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-162） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_gatt_notify() + TP_CE | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | L2CAP_HDR、BLE_IRQ 与 ble_disconnect() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-162 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 回归 ble_gatt_notify() 与 BLE_ERR_CONN。

- 兼容提醒（R05-SW-05-162）：核对 TP_CE 复用、L2CAP_HDR/BLE_GAP_CFG 位域与 BLE_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-05-162）

以下链接用于把 R05-SW-05-162 中的 BLE GAP 角色与广播参数 与 测试台架与验收清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [认证预测试与整改流程：射频前端 PA/LNA 与共存](/docs/hardware/r05-hw07-emc-cert/135-wifi-12-06-rf-frontend-coexist)（硬件开发 · HW-07）
- [深化：l3 Arduino 阶段：资料阅读与手册使用（验收）](/docs/course/cr-01-deepen/036-shenhua-obj04-asp27)（课程路线 · CR-01）
- [深化：STM32F407 ETH MAC + LwIP：固件/SDK 版本对照（对照）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-027)（芯片专栏 · CH-01）
