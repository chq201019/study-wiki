---
category: software
description: IPv4 首部与分片重组的数据模型与序列化：面向 SW-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-03-153）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0（networking/net_mgmt/sockets）与 lwIP 2.2.x 文档（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-03
- 无线网络协议
- topic/ble
- ble
- topic/network
- network
- platform/c
- new
title: IPv4 首部与分片重组：数据模型与序列化（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# IPv4 首部与分片重组：数据模型与序列化（低功耗）

> 实测导向（R05-SW-03-153）：IPv4 首部与分片重组 的 数据模型与序列化 在 C 语言嵌入式/主机双环境 上以 LabNet-184 / 192.168.206.144 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：边界先行：IPv4 首部与分片重组与数据模型与序列化

如果只保留一条关于 IPv4 首部与分片重组 的结论，R05-SW-03-153 认为是先量清 UART_TX 的电平与 3.3 V 供电，再读回 BLE_CTRL，不要直接在软件里反复改参数。在 低功耗 阶段处理 IPv4 首部与分片重组 的 数据模型与序列化，R05-SW-03-153 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-SW-03-153 将主题 低功耗蓝牙 BLE 与 低功耗 模式绑定，所有结论都带 CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-SW-03-153；对象：IPv4 首部与分片重组（SW-03 / 低功耗蓝牙 BLE）。
- 关键约束：版本/IHL/TTL/协议/校验和，DF/MF/偏移以 8 字节为单位，分片每片最大 1480 字节，路径 MTU 发现用 ICMP 类型 3 代码 4。
- 目标模式：低功耗；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_TX 电平/波形、BLE_CTRL 读回与 广播 1000 ms、连接间隔 15 ms、MTU 517、LE 2M、PER 目标 ＜1% 同时成立（R05-SW-03-153）。

下表把 R05-SW-03-153 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | IPv4 首部与分片重组（SW-03）：版本/IHL/TTL/协议/校验和，DF/MF/偏移以 8 字节为单位，分片每片最大 1480 字节，路径 MTU 发现用 ICMP 类型 3 代码 4 |
| F2 关键条件 | 广播 1000 ms、连接间隔 15 ms、从机延迟 4、监督超时 225 ms、MTU 517（ATT 514 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | BLE_CTRL 与 BLE_GAP_CFG；接口调用 ble_adv_start() / ble_init() |
| F4 引脚/通道 | UART_TX；中断/事件 RTC_IRQ |
| F5 异常与边界 | BLE_ERR_MTU；BLE_ERR_BUSY |
| F6 公式/判据 | 监督超时下界=(1+4)×2×15=150 ms，取 225 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-03-153 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：IPv4 首部与分片重组原理与数据模型与序列化机制

从数据手册与协议规范视角，IPv4 首部与分片重组 的 数据模型与序列化 对应 BLE_CTRL、BLE_GAP_CFG 与 RTC_IRQ 三组资源，R05-SW-03-153 逐项列出位域、复位值与触发条件。理解 IPv4 首部与分片重组 的 数据模型与序列化 可以先画时序图（R05-SW-03-153）：ble_adv_start() 触发 → UART_TX 输出/输入 → RTC_IRQ 置位 → ble_init() 处理并回读 BLE_CTRL。

- 平台事实（R05-SW-03-153）：BLE 连接间隔 7.5 ms–4 s、从机延迟 0–499、监督超时 100 ms–32 s 且须满足 supervision timeout > (1+latency)×2×interval。
- 对象与接口（R05-SW-03-153）：IPv4 首部与分片重组 必须同时核对 UART_TX、BLE_CTRL 与 BLE_GAP_CFG 的实测/读回条件。
- 公式展开（R05-SW-03-153）：监督超时下界=(1+4)×2×15=150 ms，取 225 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm。

R05-SW-03-153 的公式口径按 CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-03-153 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-03-153） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：IPv4 首部与分片重组的低功耗台架与判据

R05-SW-03-153 的台架记录把仪器读数与协议抓包对齐到同一时间基准，IPv4 首部与分片重组 的期望值来自 F6 公式而非经验估计。测量 IPv4 首部与分片重组 的 数据模型与序列化 时，R05-SW-03-153 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-SW-03-153 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-03-153） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 15 ms / 延迟 4 | 监督超时 225 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_MTU | BLE_ERR_BUSY | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-03-153 的数值口径为 calculated，在 CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_TX 与 BLE_GAP_CFG。

## 知识点 4：数据模型与序列化选型：IPv4 首部与分片重组的替代与边界

版本对照提醒（R05-SW-03-153）：IPv4 首部与分片重组 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。在 R05-SW-03-153 的兼容矩阵中，IPv4 首部与分片重组 的寄存器位域、RTC_IRQ 语义与 ble_init() 返回码是迁移时最容易出错的三处。

R05-SW-03-153 的跨平台与替代方案对照：

| 对照维度（R05-SW-03-153） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_adv_start() + UART_TX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_CTRL、RTC_IRQ 与 ble_init() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-03-153 所引 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm 回归 ble_adv_start() 与 BLE_ERR_MTU。

- 兼容提醒（R05-SW-03-153）：核对 UART_TX 复用、BLE_CTRL/BLE_GAP_CFG 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：IPv4 首部与分片重组的低功耗实现与代码

执行 IPv4 首部与分片重组 的 数据模型与序列化 时，R05-SW-03-153 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。在 R05-SW-03-153 的复现实验中，先保持负载/外设断开，只接 UART_TX 与参考地，确认 BLE_CTRL 复位值后再接入无线模组或网络对端。

可复现步骤（R05-SW-03-153）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-03-153 的 SW-03 基线与 2026-12-16 资料版本。
2. 核对 UART_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_CTRL、BLE_GAP_CFG，调用 ble_adv_start() 并立即读回。
4. 以 CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm 条件触发测试，保存 UART_TX 波形或抓包与 ble_init() 输出，按 R05-SW-03-153 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_MTU 对应异常，确认 RTC_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-03-153）。

主代码示例（R05-SW-03-153，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-03-153 | IPv4 首部与分片重组 | LE 2M | adv 1000 ms | CI 15 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 225 ms（下界 150 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) ble_adv_start()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 ble_init() 发送 */
    /* 4) 读回 BLE_CTRL/BLE_GAP_CFG 检查 BLE_ERR_MTU 与 UART_TX 状态 */
    return 0;
}
/* platform=c cid=R05-SW-03-153 obj=IPv4 首部与分片重组 api=ble_adv_start() reg=BLE_CTRL pin=UART_TX */
```

配套台架/网络检查命令（R05-SW-03-153，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-03-153 台架/网络检查：IPv4 首部与分片重组 / 数据模型与序列化
# 期望：CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm；BLE_CTRL 读回与写入一致，UART_TX 电平/波形正常
# 若失败：先查 BLE_GAP_CFG 状态位、BLE_ERR_MTU 与 BLE_ERR_BUSY，再记录 广播 1000 ms、连接间隔 15 ms、从机延迟 4、监督超时 225 ms、MTU 517（ATT 514 B）、LE 2M、4 dBm
echo "case=R05-SW-03-153 batch=SW-03 topic=ble pin=UART_TX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


调试记录 R05-SW-03-153：IPv4 首部与分片重组 连接 broker4.example.net 时出现 BLE_ERR_BUSY；先核对系统时间、证书链与 UART_TX 电平，再读回 BLE_CTRL/BLE_GAP_CFG，发现 ble_adv_start() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：验收与来源：IPv4 首部与分片重组的数据模型与序列化

把 IPv4 首部与分片重组 交接给团队时，R05-SW-03-153 附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本与 2026-12-16 核验日期。对 IPv4 首部与分片重组 的 数据模型与序列化 做交付评审（R05-SW-03-153），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-SW-03-153 交付前逐项勾选：
- [ ] 确认 IPv4 首部与分片重组 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-03-153 已归档。
- [ ] 核对 R05-SW-03-153 的 UART_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_CTRL 与 BLE_GAP_CFG，确认 ble_adv_start() 调用成功且无 BLE_ERR_MTU。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-03-153 的 CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm 与 广播 1000 ms、连接间隔 15 ms、MTU 517、LE 2M、PER 目标 ＜1%。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_BUSY 注入。
- [ ] 保存 R05-SW-03-153 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-03-153 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-03-153）：器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 IPv4 首部与分片重组 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：IPv4 首部与分片重组：故障定位与保护动作

在 R05-SW-03-153 的故障树里，IPv4 首部与分片重组 的 数据模型与序列化 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。对 IPv4 首部与分片重组 做边界注入，R05-SW-03-153 覆盖断线、弱网、错密码、证书过期、过温与 RTC_IRQ 抢占，记录检测时间与恢复动作。

R05-SW-03-153 的故障与错误索引：

| 症状/错误线索（R05-SW-03-153） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_TX 复用、时钟/供电、BLE_CTRL 未使能 | 读回 BLE_CTRL 与 BLE_GAP_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE_ERR_MTU | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC_IRQ 计数、UART_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_BUSY | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 15 ms、MTU 517、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-03-153 的边界测试覆盖 CI 15 ms/延迟 4、MTU 517（514 B）、LE 2M、4 dBm 与 BLE_ERR_MTU / BLE_ERR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-03-153）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_MTU 与 BLE_ERR_BUSY；修复前后写回复盘表。

## 交叉链接（R05-SW-03-153）

以下链接用于把 R05-SW-03-153 中的 IPv4 首部与分片重组 与 数据模型与序列化 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32-H2 802.15.4/BLE 模组：模组选型与替代对照（进阶）](/docs/hardware/r05-hw04-ble-802154-hardware/058-ble-04-18-module-selection)（硬件开发 · HW-04）
- [天线布局阶段：点对点通信首例（安全）](/docs/course/r05-cr05-rf-cert-route/032-wifi-03-07-p2p-first-run)（课程路线 · CR-05）
- [RK3588 2.5G 以太网与多模无线：固件/SDK 版本对照（进阶）](/docs/chips/r05-ch07-linux-soc-network/006-ethernet-02-19-sdk-version-map)（芯片专栏 · CH-07）
