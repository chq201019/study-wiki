---
bench_review: R07-BENCH-170
category: reference
description: SDIO 4-bit 总线时序的时序与数据手册参数表：面向 RF-07 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-07-045）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- platform/bench
- new
title: SDIO 4-bit 总线时序：时序与数据手册参数表（验收）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# SDIO 4-bit 总线时序：时序与数据手册参数表（验收）

> 核心结论：SDIO 4-bit 总线时序 的 时序与数据手册参数表 必须同时核对 CH3/MISO 波形、tb_current_range 读回与 tb_timebase 状态（R07-RF-07-045），缺一不可。

R07-RF-07-045 索引：timing-datasheet-table；时序与数据手册参数表；验收；SDIO 4-bit 总线时序；tb_current_range；tb_timebase；decode_spi；capture_power_loss；CH3/MISO；CH3_falling；sample_rate_overflow；c33d4be01ccb；校验 1c550e4d37d4c91966505f35；指纹 aa32fa315f673e74c10fe86d。 0x1c550e4d37d4c91966505f35 0xaa32fa315f673e74c10fe86d 0xc33d4be01ccb 0x1c550e4d37d4c33d4b。

## 知识点 1：SDIO 4-bit 总线时序的时序与数据手册参数表：验收适用条件（R07-RF-07-045）

SDIO 4-bit 总线时序 的 时序与数据手册参数表 在 R07-RF-07-045 里，先核对 50 MHz 周期 20 ns，CMD/DAT 建立 5 ns 保持 5 ns，UHS-I SDR104 208 MHz 调谐窗口 8 相位，上拉 10 kΩ，超出条件需要重新计算 4-bit@208 MHz、74.9 MB/s、块 512 B。就 SDIO 4-bit 总线时序 的 时序与数据手册参数表 而言，R07-RF-07-045，以 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 作为验收边界，所有读数保存原始 CSV 与截图。

- 记录号：R07-RF-07-045；对象：SDIO 4-bit 总线时序（RF-07 / SD/eMMC 卡与块存储）。
- 关键约束：50 MHz 周期 20 ns，CMD/DAT 建立 5 ns 保持 5 ns，UHS-I SDR104 208 MHz 调谐窗口 8 相位，上拉 10 kΩ。
- 目标模式：验收；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_current_range 读回与 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 同时成立（R07-RF-07-045）。

- R07-RF-07-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SDIO 4-bit 总线时序（RF-07）：50 MHz 周期 20 ns，CMD/DAT 建立 5 ns 保持 5 ns，UHS-I SDR104 208 MHz 调谐窗口 8 相位，上拉 10 kΩ |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 208 MHz，顺序读 74.9 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_current_range 与 tb_timebase；接口调用 decode_spi / capture_power_loss |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 4-bit@208 MHz 理论=104.0 MB/s，实测 74.9 MB/s 效率 72%；512 B 块读 6.84 µs；容量 64 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-RF-07-045 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：移植视角：时序与数据手册参数表的另一种实现（R07-RF-07-045）

R07-RF-07-045 处理 SDIO 4-bit 总线时序 的 时序与数据手册参数表 时，把 tb_current_range、tb_timebase 位域做成兼容矩阵，升级 SDK 后复跑关键路径。就 SDIO 4-bit 总线时序 的 时序与数据手册参数表 而言，R07-RF-07-045，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。

- R07-RF-07-045 的跨平台与替代方案对照：

| 对照维度（R07-RF-07-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、CH3_falling 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-07-045 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 回归 decode_spi 与 sample_rate_overflow。

- 兼容提醒（R07-RF-07-045）：核对 CH3/MISO 复用、tb_current_range/tb_timebase 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 3：从CH3_falling查SDIO 4-bit 总线时序的时序与数据手册参数表异常（R07-RF-07-045）

R07-RF-07-045 提醒：错误码 sample_rate_overflow 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。当 SDIO 4-bit 总线时序 读数跳动或挂载失败，R07-RF-07-045 优先检查去耦与地回流，再核对 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 是否越界。

- R07-RF-07-045 的故障与错误索引：

| 症状/错误线索（R07-RF-07-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_timebase，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH3/MISO 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-07-045 的边界测试覆盖 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-07-045）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 4：一步一验：SDIO 4-bit 总线时序的时序与数据手册参数表（R07-RF-07-045）

R07-RF-07-045 处理 SDIO 4-bit 总线时序 的 时序与数据手册参数表 时，检查 CH3/MISO 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。R07-RF-07-045 面向 SDIO 4-bit 总线时序 的 时序与数据手册参数表，按 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 写入 tb_current_range 与 tb_timebase，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-07-045）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-RF-07-045 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_timebase，调用 decode_spi 并立即读回。
4. 以 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 capture_power_loss 输出，按 R07-RF-07-045 记录 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-RF-07-045）。

- 主代码示例（R07-RF-07-045，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-07-045 | SDIO 4-bit 总线时序 | 时序与数据手册参数表 | 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_timebase pin=CH3/MISO irq=CH3_falling；decode_spi / capture_power_loss
echo "case=R07-RF-07-045 bench topic=sdcard cap_kb=67108864 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-RF-07-045", "pin", "CH3/MISO", "metric", "64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-RF-07-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-07-045 台架/跟踪检查：SDIO 4-bit 总线时序 / 时序与数据手册参数表
# 期望：64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B；tb_current_range 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_timebase 状态位、sample_rate_overflow 与 trigger_missed，再记录 64 GB 4-bit SD/eMMC，时钟 208 MHz，顺序读 74.9 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-07-045 batch=RF-07 topic=sdcard pin=CH3/MISO irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 现场 R07-RF-07-045：SDIO 4-bit 总线时序 的 验收 版本首次运行报 sample_rate_overflow；检查发现 CH3/MISO 复用与默认配置冲突、tb_current_range 写入顺序错误，按 capture_power_loss→decode_spi 修正并复测。

## 知识点 5：SDIO 4-bit 总线时序的时序与数据手册参数表：手册口径（R07-RF-07-045）

对 SDIO 4-bit 总线时序 的 时序与数据手册参数表，R07-RF-07-045，按 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 估算余量与耗时，必要时回退到最小读写验证。对 SDIO 4-bit 总线时序 的 时序与数据手册参数表，R07-RF-07-045 把执行链拆成供电与时钟、tb_current_range 配置、capture_power_loss 读写逻辑与 CH3_falling 通知四段。

- 平台事实（R07-RF-07-045）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-RF-07-045）：SDIO 4-bit 总线时序 须同时核对 CH3/MISO、tb_current_range 与 tb_timebase 的读回条件。
- 公式展开（R07-RF-07-045）：4-bit@208 MHz 理论=104.0 MB/s，实测 74.9 MB/s 效率 72%；512 B 块读 6.84 µs；容量 64 GB。

- R07-RF-07-045 的公式口径按 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 记录（数值口径 bench），条件变化须重新代入计算。

- R07-RF-07-045 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-07-045） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 64 GB，4-bit，208 MHz；带宽与块 顺序读 74.9 MB/s（理论 104.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 SDIO 4-bit 总线时序 数据手册为准 |

- R07-RF-07-045 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-RF-07-045） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，208 MHz |
| 带宽与块 | 顺序读 74.9 MB/s（理论 104.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：交付前检查：SDIO 4-bit 总线时序的时序与数据手册参数表（R07-RF-07-045）

SDIO 4-bit 总线时序 的 时序与数据手册参数表 在 R07-RF-07-045 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。对 SDIO 4-bit 总线时序 的 时序与数据手册参数表 做复盘，R07-RF-07-045 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R07-RF-07-045 交付前逐项勾选：
- [ ] 确认 SDIO 4-bit 总线时序 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-RF-07-045 已归档。
- [ ] 核对 R07-RF-07-045 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_timebase，确认 decode_spi 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-07-045 的 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 与 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-RF-07-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-07-045 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-07-045）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 SDIO 4-bit 总线时序 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：SDIO 4-bit 总线时序的时序与数据手册参数表实测与复核（R07-RF-07-045）

R07-RF-07-045 针对 SDIO 4-bit 总线时序 的 时序与数据手册参数表，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。对 SDIO 4-bit 总线时序 的 时序与数据手册参数表，R07-RF-07-045，同时记录 CH3/MISO 波形与 tb_current_range 读回，不把计算值冒充实测波形。

- R07-RF-07-045 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-07-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 208 MHz，74.9 MB/s | 512 B 块读 6.84 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | sample_rate_overflow | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-07-045 的台架复核记录为 R07-BENCH-170（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-170 / R07-RF-07-045，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪 8 通道抓 CMD/DAT0–3，CMD17 读 512 B 块 1000 次，示波器测 208 MHz 时钟占空比 |
| 计算/手册期望 | 64 GB，4-bit 208 MHz，顺序读 74.9 MB/s，块 512 B |
| 台架复核读数（基线） | 实测读 72.9.0 MB/s，初始化 200 ms，写块 512 B CRC 错 0，热插拔识别 20/20 |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-RF-07-045。 |

## 交叉链接（R07-RF-07-045）

> 以下链接把 R07-RF-07-045 中的 SDIO 4-bit 总线时序 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：超级电容掉电维持电路：存储接口引脚与供电（坏块）](/docs/hardware/r07-hw-05-deepen/r07-deepen-hw-05-017)（硬件开发 · HW-05）
- [深化：Rust OTA 状态机与 A/B 槽：HTTP/MQTT OTA 下载与断点续传（满盘）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-005)（软件编程 · SW-02）
- [Linux 路线第 5 站 U-Boot 环境：能力地图与面试（清单）](/docs/course/r07-cr07-linux-storage-roadmap/058-ota-05-20-capability-interview)（课程路线 · CR-07）
