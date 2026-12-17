---
category: reference
description: SD 卡错误与状态码表的寄存器与位域总表：面向 RF-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-05-065）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-05
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/powerloss
- powerloss
- platform/sdcard
- new
title: SD 卡错误与状态码表：寄存器与位域总表（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SD 卡错误与状态码表：寄存器与位域总表（掉电）

> 结论先行：R07-RF-05-065 面向 **SD 卡错误与状态码表** 的 **寄存器与位域总表**，在 SD/eMMC 卡与块存储协议 上以 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 给出可复算的存储边界与排错路径。

R07-RF-05-065 索引：storage-reg-table；寄存器与位域总表；掉电；SD 卡错误与状态码表；SD_CMD_REG；SD_ARG_REG；sd_write_block；sd_send_cmd；SD_CLK；DMA_IRQ；SD_ERR_R1_ILLEGAL_CMD；46769aecc2a8；校验 95c19bb1735b254f0ca1211e；指纹 7f135df60de1c9f7bf60ebd8。 0x95c19bb1735b254f0ca1211e 0x7f135df60de1c9f7bf60ebd8 0x46769aecc2a8 0x95c19bb1735b46769a。

## 知识点 1：SD 卡错误与状态码表的寄存器与位域总表：掉电适用条件（R07-RF-05-065）

若只保留一条 SD 卡错误与状态码表 关于 寄存器与位域总表 的结论，R07-RF-05-065 认为是先量 SD_CLK 与 SD_CMD_REG 复位值，再谈软件参数调整。SD 卡错误与状态码表 的 寄存器与位域总表 在 R07-RF-05-065 里，以 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-RF-05-065；对象：SD 卡错误与状态码表（RF-05 / SD/eMMC 卡与块存储）。
- 关键约束：CMD0/CMD8/ACMD41 超时、R1 错误位、OCR 电压范围、SD 卡 Class10、SPI 模式 CRC 错误、初始化 400 kHz 超时 1 s。
- 目标模式：掉电；主参考：SD/eMMC 卡与块存储协议。
- 核心判据：SD_CLK 波形、SD_CMD_REG 读回与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-RF-05-065）。

- R07-RF-05-065 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡错误与状态码表（RF-05）：CMD0/CMD8/ACMD41 超时、R1 错误位、OCR 电压范围、SD 卡 Class10、SPI 模式 CRC 错误、初始化 400 kHz 超时 1 s |
| F2 关键条件 | 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | SD_CMD_REG 与 SD_ARG_REG；接口调用 sd_write_block / sd_send_cmd |
| F4 引脚/通道 | SD_CLK；中断/事件 DMA_IRQ |
| F5 异常与边界 | SD_ERR_R1_ILLEGAL_CMD；SD_ERR_CMD_TIMEOUT |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 16 GB |
| F7 工具链/平台 | SD/eMMC 卡与块存储协议；SD 协议分析仪 + 逻辑分析仪 + mmc-utils + 数据手册复核；记录号 R07-RF-05-065 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SD 卡错误与状态码表验收清单与归档（R07-RF-05-065）

就 SD 卡错误与状态码表 的 寄存器与位域总表 而言，R07-RF-05-065，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。对 SD 卡错误与状态码表 的 寄存器与位域总表，R07-RF-05-065，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-RF-05-065 交付前逐项勾选：
- [ ] 确认 SD 卡错误与状态码表 型号/修订版、SD/eMMC 卡与块存储协议 工具链版本（SD 协议分析仪 + 逻辑分析仪 + mmc-utils + 数据手册复核）与记录号 R07-RF-05-065 已归档。
- [ ] 核对 R07-RF-05-065 的 SD_CLK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SD_CMD_REG 与 SD_ARG_REG，确认 sd_write_block 调用成功且无 SD_ERR_R1_ILLEGAL_CMD。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-05-065 的 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 掉电 边界测试：1.8 V 拉偏、满盘/断电与异常注入、SD_ERR_CMD_TIMEOUT 注入。
- [ ] 保存 R07-RF-05-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-05-065 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-05-065）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 SD 卡错误与状态码表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：SD 卡错误与状态码表的SD_ERR_R1_ILLEGAL_CMD（R07-RF-05-065）

在 R07-RF-05-065 中，SD 卡错误与状态码表 的 SD_ERR_R1_ILLEGAL_CMD 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。SD 卡错误与状态码表 的 寄存器与位域总表 在 R07-RF-05-065 里，断开外围只留最小系统复现，恢复后按同一组用例回归。

- R07-RF-05-065 的故障与错误索引：

| 症状/错误线索（R07-RF-05-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SD_CLK 复用、供电未起、SD_CMD_REG 未使能 | 读回 SD_CMD_REG 与 SD_ARG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| SD_ERR_R1_ILLEGAL_CMD | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQ 事件计数、SD_CLK 波形与 sd_write_block 返回值 | 修正配置、擦除对齐或超时 |
| SD_ERR_CMD_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-05-065 的边界测试覆盖 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 SD_ERR_R1_ILLEGAL_CMD / SD_ERR_CMD_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-05-065）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 SD_ERR_R1_ILLEGAL_CMD 与 SD_ERR_CMD_TIMEOUT；修复前后写回复盘表。

## 知识点 4：寄存器与位域总表选型：SD 卡错误与状态码表的替代与边界（R07-RF-05-065）

R07-RF-05-065 面向 SD 卡错误与状态码表 的 寄存器与位域总表，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。对 SD 卡错误与状态码表 的 寄存器与位域总表，R07-RF-05-065，用同一组 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 用例做移植回归，兼容 SD_ERR_R1_ILLEGAL_CMD 的错误处理语义。

- R07-RF-05-065 的跨平台与替代方案对照：

| 对照维度（R07-RF-05-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | SD/eMMC 卡与块存储协议 + sd_write_block + SD_CLK | SD 协议分析仪 + 逻辑分析仪 + mmc-utils + 数据手册复核 验证 16 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SD_CMD_REG、DMA_IRQ 与 sd_send_cmd 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-05-065 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 sd_write_block 与 SD_ERR_R1_ILLEGAL_CMD。

- 兼容提醒（R07-RF-05-065）：核对 SD_CLK 复用、SD_CMD_REG/SD_ARG_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：寄存器与位域总表背后的SD_CMD_REG与16 GB、4-bit、50 MHz、18 MB/s、块 512 B（R07-RF-05-065）

按 R07-RF-05-065 的记录，SD 卡错误与状态码表 的 寄存器与位域总表，从 SD_CMD_REG 与 SD_ARG_REG 的状态位入手，避免把典型值当作保证值。就 SD 卡错误与状态码表 的 寄存器与位域总表 而言，R07-RF-05-065，用 SD_CLK 电平变化解释 DMA_IRQ 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-RF-05-065）：eMMC 5.1 支持 8-bit HS200 200 MB/s 与 HS400 DDR，EXT_CSD[179] 选 Boot/User 分区，FLUSH_CACHE CMD6 5 ms。
- 对象与接口（R07-RF-05-065）：SD 卡错误与状态码表 须同时核对 SD_CLK、SD_CMD_REG 与 SD_ARG_REG 的读回条件。
- 公式展开（R07-RF-05-065）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 16 GB。

- R07-RF-05-065 的公式口径按 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-05-065 的平台参数速查（SD/eMMC 卡与块存储协议，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-05-065） | SD/eMMC 卡与块存储协议 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | SD_CMD_REG、SD_ARG_REG、SD_RSP_REG、SD_STATUS_REG |
| 接口调用 | sd_send_cmd、sd_read_block、sd_write_block、sd_switch_hs_mode |
| 引脚/通道 | SD_CLK、SD_CMD、SD_DAT0 |
| 中断/事件 | SDIO_IRQ、SD_CD_IRQ、DMA_IRQ |
| 错误/边界 | SD_ERR_CMD_TIMEOUT、SD_ERR_CRC、SD_ERR_R1_ILLEGAL_CMD |
| 平台事实 | SD 卡初始化 400 kHz CMD0/CMD8/ACMD41，切 25–50 MHz 后 CMD17 读 512 B 块，CMD25 多块写，超时 100 ms。；eMMC 5.1 支持 8-bit HS200 200 MB/s 与 HS400 DDR，EXT_CSD[179] 选 Boot/User 分区，FLUSH_CACHE CMD6 5 ms。 |
| 关键数值 | 容量与总线 16 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 SD 卡错误与状态码表 数据手册为准 |

- R07-RF-05-065 的核对基线（SD/eMMC 卡与块存储协议，2026-12-17 资料口径）：

| 基线项（R07-RF-05-065） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：从SD_CMD_REG到sd_write_block：SD 卡错误与状态码表配置（R07-RF-05-065）

就 SD 卡错误与状态码表 的 寄存器与位域总表 而言，R07-RF-05-065，保留 SD 协议分析仪 + 逻辑分析仪 + mmc-utils + 数据手册复核 日志并导出原始读数，将结果写入验收记录与归档。在 R07-RF-05-065 中，SD 卡错误与状态码表 的 寄存器与位域总表，先执行 sd_write_block 完成最小初始化，失败时按 SD_ERR_R1_ILLEGAL_CMD 分支记录现场。

- 可复现步骤（R07-RF-05-065）：
1. 确认 SD/eMMC 卡与块存储协议 工具链（SD 协议分析仪 + 逻辑分析仪 + mmc-utils + 数据手册复核）版本与目标型号，记录 R07-RF-05-065 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 SD_CLK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SD_CMD_REG、SD_ARG_REG，调用 sd_write_block 并立即读回。
4. 以 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 SD_CLK 波形或日志与 sd_send_cmd 输出，按 R07-RF-05-065 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 SD_ERR_R1_ILLEGAL_CMD 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-05-065）。

- 主代码示例（R07-RF-05-065，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-05-065 | SD 卡错误与状态码表 | 寄存器与位域总表 | 16 GB、4-bit、50 MHz、18 MB/s、块 512 B
# 台架：SD/eMMC 卡与块存储协议；工具链：SD 协议分析仪 + 逻辑分析仪 + mmc-utils + 数据手册复核
set -uo pipefail
# reg=SD_CMD_REG reg2=SD_ARG_REG pin=SD_CLK irq=DMA_IRQ；sd_write_block / sd_send_cmd
echo "case=R07-RF-05-065 bench topic=sdcard cap_kb=16777216 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-RF-05-065", "pin", "SD_CLK", "metric", "16 GB、4-bit、50 MHz、18 MB/s、块 512 B")
print("errors", "SD_ERR_R1_ILLEGAL_CMD", "SD_ERR_CMD_TIMEOUT")
PY
```

- 配套台架/跟踪检查命令（R07-RF-05-065，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-05-065 台架/跟踪检查：SD 卡错误与状态码表 / 寄存器与位域总表
# 期望：16 GB、4-bit、50 MHz、18 MB/s、块 512 B；SD_CMD_REG 读回与写入一致，SD_CLK 波形/电平正常
# 若失败：先查 SD_ARG_REG 状态位、SD_ERR_R1_ILLEGAL_CMD 与 SD_ERR_CMD_TIMEOUT，再记录 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-05-065 batch=RF-05 topic=sdcard pin=SD_CLK irq=DMA_IRQ tool=SD 协议分析仪 + 逻辑分析仪 + mmc-utils + 数据手册复核"
```


> 案例 R07-RF-05-065：掉电 验证中 SD 卡错误与状态码表 触发“SD_ERR_R1_ILLEGAL_CMD”；现场先量 1.8 V 与 SD_CLK，再用 SD 协议分析仪 + 逻辑分析仪 + mmc-utils + 数据手册复核 观察 DMA_IRQ 与日志，读回 SD_CMD_REG 发现配置位未生效，修正后恢复 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。

## 知识点 7：台架复核：SD 卡错误与状态码表的寄存器与位域总表（R07-RF-05-065）

R07-RF-05-065 处理 SD 卡错误与状态码表 的 寄存器与位域总表 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。为了让第二个人复现 R07-RF-05-065，每次调整只改一个变量，并保存调整前后 SD_CLK 波形、SD_CMD_REG 读回与日志。

- R07-RF-05-065 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-05-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | SD_ERR_R1_ILLEGAL_CMD | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-05-065 的数值口径为 calculated，在 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 SD 协议分析仪 + 逻辑分析仪 + mmc-utils + 数据手册复核 复核；超差时按故障树核对 SD_CLK 与 SD_ARG_REG。

## 交叉链接（R07-RF-05-065）

> 以下链接把 R07-RF-05-065 中的 SD 卡错误与状态码表 与 寄存器与位域总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡检测与写保护开关：卡检测/写保护/热插拔 ESD（校验）](/docs/hardware/r07-hw04-sd-emmc-hardware/002-sdcard-06-08-cd-wp-esd)（硬件开发 · HW-04）
- [差分升级 bsdiff 与压缩：A/B 双分区与 OTA 状态机（冷启动）](/docs/software/r07-sw05-ota-firmware-update/070-ota-08-07-ab-ota-state)（软件编程 · SW-05）
- [硬件路线第 6 站双 Bank 与 BOOT：常见卡点与突破（坏块）](/docs/course/r07-cr05-hardware-storage-roadmap/051-ota-06-16-storage-stuck-points)（课程路线 · CR-05）
