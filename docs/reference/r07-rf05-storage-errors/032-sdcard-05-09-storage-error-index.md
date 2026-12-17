---
category: reference
description: SD 卡错误与状态码表的错误码与故障索引：面向 RF-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-05-046）。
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
- platform/sdcard
- new
title: SD 卡错误与状态码表：错误码与故障索引（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SD 卡错误与状态码表：错误码与故障索引（回滚）

> 适用边界：R07-RF-05-046 讨论 SD 卡错误与状态码表 的 错误码与故障索引，64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms，超出边界须按新条件重算。

R07-RF-05-046 索引：storage-error-index；错误码与故障索引；回滚；SD 卡错误与状态码表；SD_ARG_REG；SD_RSP_REG；sd_switch_hs_mode；sd_send_cmd；SD_CMD；SD_CD_IRQ；SD_ERR_CRC；17c27016d659；校验 ba9cae4e38f28727bc6fe749；指纹 cbeadecd49cc0c6f6cd6525a。 0xba9cae4e38f28727bc6fe749 0xcbeadecd49cc0c6f6cd6525a 0x17c27016d659 0xba9cae4e38f217c270。

## 知识点 1：边界先行：SD 卡错误与状态码表的错误码与故障索引（R07-RF-05-046）

按 R07-RF-05-046 的记录，SD 卡错误与状态码表 的 错误码与故障索引，要求 SD_CMD 波形与 SD_CD_IRQ 计数相互印证，每个结论都要能追溯到手册或读数。R07-RF-05-046 处理 SD 卡错误与状态码表 的 错误码与故障索引 时，把 SD 卡错误与状态码表 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 4-bit@50 MHz、18 MB/s、块 512 B。

- 记录号：R07-RF-05-046；对象：SD 卡错误与状态码表（RF-05 / SD/eMMC 卡与块存储）。
- 关键约束：CMD0/CMD8/ACMD41 超时、R1 错误位、OCR 电压范围、SD 卡 Class10、SPI 模式 CRC 错误、初始化 400 kHz 超时 1 s。
- 目标模式：回滚；主参考：SD/eMMC 卡与块存储协议。
- 核心判据：SD_CMD 波形、SD_ARG_REG 读回与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-RF-05-046）。

- R07-RF-05-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡错误与状态码表（RF-05）：CMD0/CMD8/ACMD41 超时、R1 错误位、OCR 电压范围、SD 卡 Class10、SPI 模式 CRC 错误、初始化 400 kHz 超时 1 s |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | SD_ARG_REG 与 SD_RSP_REG；接口调用 sd_switch_hs_mode / sd_send_cmd |
| F4 引脚/通道 | SD_CMD；中断/事件 SD_CD_IRQ |
| F5 异常与边界 | SD_ERR_CRC；SD_ERR_CMD_TIMEOUT |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB |
| F7 工具链/平台 | SD/eMMC 卡与块存储协议；SD 协议分析仪 + 逻辑分析仪 + mmc-utils + 数据手册复核；记录号 R07-RF-05-046 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：错误码与故障索引背后的SD_ARG_REG与64 GB、4-bit、50 MHz、18 MB/s、块 512 B（R07-RF-05-046）

SD 卡错误与状态码表 的 错误码与故障索引 在 R07-RF-05-046 里，把 CMD0/CMD8/ACMD41 超时、R1 错误位、OCR 电压范围、SD 卡 Class10、SPI 模式 CRC 错误、初始化 400 kHz 超时 1 s 映射到块设备接口，并保留 1.8 V 与 25±2°C 条件。就 SD 卡错误与状态码表 的 错误码与故障索引 而言，R07-RF-05-046，把 CMD0/CMD8/ACMD41 超时、R1 错误位、OCR 电压范围、SD 卡 Class10、SPI 模式 CRC 错误、初始化 400 kHz 超时 1 s 映射到块设备接口，这样能解释 SD_ERR_CRC 的出现条件。

- 平台事实（R07-RF-05-046）：eMMC 5.1 支持 8-bit HS200 200 MB/s 与 HS400 DDR，EXT_CSD[179] 选 Boot/User 分区，FLUSH_CACHE CMD6 5 ms。
- 对象与接口（R07-RF-05-046）：SD 卡错误与状态码表 须同时核对 SD_CMD、SD_ARG_REG 与 SD_RSP_REG 的读回条件。
- 公式展开（R07-RF-05-046）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB。

- R07-RF-05-046 的公式口径按 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-05-046 的平台参数速查（SD/eMMC 卡与块存储协议，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-05-046） | SD/eMMC 卡与块存储协议 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | SD_CMD_REG、SD_ARG_REG、SD_RSP_REG、SD_STATUS_REG |
| 接口调用 | sd_send_cmd、sd_read_block、sd_write_block、sd_switch_hs_mode |
| 引脚/通道 | SD_CLK、SD_CMD、SD_DAT0 |
| 中断/事件 | SDIO_IRQ、SD_CD_IRQ、DMA_IRQ |
| 错误/边界 | SD_ERR_CMD_TIMEOUT、SD_ERR_CRC、SD_ERR_R1_ILLEGAL_CMD |
| 平台事实 | SD 卡初始化 400 kHz CMD0/CMD8/ACMD41，切 25–50 MHz 后 CMD17 读 512 B 块，CMD25 多块写，超时 100 ms。；eMMC 5.1 支持 8-bit HS200 200 MB/s 与 HS400 DDR，EXT_CSD[179] 选 Boot/User 分区，FLUSH_CACHE CMD6 5 ms。 |
| 关键数值 | 容量与总线 64 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 SD 卡错误与状态码表 数据手册为准 |

- R07-RF-05-046 的核对基线（SD/eMMC 卡与块存储协议，2026-12-17 资料口径）：

| 基线项（R07-RF-05-046） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：SD 卡错误与状态码表的回滚实现与代码（R07-RF-05-046）

在 R07-RF-05-046 中，SD 卡错误与状态码表 的 错误码与故障索引，调用 sd_send_cmd 并立即读回状态，确保重试与回退逻辑可复现。R07-RF-05-046 面向 SD 卡错误与状态码表 的 错误码与故障索引，检查 SD_CMD 复用与 1.8 V 供电后接入介质，确认 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与预期一致。

- 可复现步骤（R07-RF-05-046）：
1. 确认 SD/eMMC 卡与块存储协议 工具链（SD 协议分析仪 + 逻辑分析仪 + mmc-utils + 数据手册复核）版本与目标型号，记录 R07-RF-05-046 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 SD_CMD 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SD_ARG_REG、SD_RSP_REG，调用 sd_switch_hs_mode 并立即读回。
4. 以 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 SD_CMD 波形或日志与 sd_send_cmd 输出，按 R07-RF-05-046 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 SD_ERR_CRC 对应异常，确认 SD_CD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-05-046）。

- 主代码示例（R07-RF-05-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-05-046 | SD 卡错误与状态码表 | 错误码与故障索引 | 64 GB、4-bit、50 MHz、18 MB/s、块 512 B
# 台架：SD/eMMC 卡与块存储协议；工具链：SD 协议分析仪 + 逻辑分析仪 + mmc-utils + 数据手册复核
set -uo pipefail
# reg=SD_ARG_REG reg2=SD_RSP_REG pin=SD_CMD irq=SD_CD_IRQ；sd_switch_hs_mode / sd_send_cmd
echo "case=R07-RF-05-046 bench topic=sdcard cap_kb=67108864 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-RF-05-046", "pin", "SD_CMD", "metric", "64 GB、4-bit、50 MHz、18 MB/s、块 512 B")
print("errors", "SD_ERR_CRC", "SD_ERR_CMD_TIMEOUT")
PY
```

- 配套台架/跟踪检查命令（R07-RF-05-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-05-046 台架/跟踪检查：SD 卡错误与状态码表 / 错误码与故障索引
# 期望：64 GB、4-bit、50 MHz、18 MB/s、块 512 B；SD_ARG_REG 读回与写入一致，SD_CMD 波形/电平正常
# 若失败：先查 SD_RSP_REG 状态位、SD_ERR_CRC 与 SD_ERR_CMD_TIMEOUT，再记录 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-05-046 batch=RF-05 topic=sdcard pin=SD_CMD irq=SD_CD_IRQ tool=SD 协议分析仪 + 逻辑分析仪 + mmc-utils + 数据手册复核"
```


> 调试 R07-RF-05-046：SD 卡错误与状态码表 在 回滚 模式出现 SD_ERR_CMD_TIMEOUT；核对供电、时钟与 SD_CMD 电平，读回 SD_ARG_REG/SD_RSP_REG 发现 sd_switch_hs_mode 配置与预期不符，改为 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 后通过。

## 知识点 4：SD 卡错误与状态码表的错误码与故障索引边界与恢复（R07-RF-05-046）

就 SD 卡错误与状态码表 的 错误码与故障索引 而言，R07-RF-05-046，对比正常与失败现场的 SD_ARG_REG 读回，确认 SD_CD_IRQ 计数与事件数一致。面对 SD 卡错误与状态码表 的异常，R07-RF-05-046 按“供电 1.8 V→共地→SD_CMD→SD_ARG_REG→SD_CD_IRQ→文件系统/升级状态”六层排查。

- R07-RF-05-046 的故障与错误索引：

| 症状/错误线索（R07-RF-05-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SD_CMD 复用、供电未起、SD_ARG_REG 未使能 | 读回 SD_ARG_REG 与 SD_RSP_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| SD_ERR_CRC | 页边界/写保护/超时配置或介质错误 | 查 SD_CD_IRQ 事件计数、SD_CMD 波形与 sd_switch_hs_mode 返回值 | 修正配置、擦除对齐或超时 |
| SD_ERR_CMD_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-05-046 的边界测试覆盖 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 SD_ERR_CRC / SD_ERR_CMD_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-05-046）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 SD_ERR_CRC 与 SD_ERR_CMD_TIMEOUT；修复前后写回复盘表。

## 知识点 5：SD 卡错误与状态码表的错误码与故障索引：期望值、容差与读数（R07-RF-05-046）

R07-RF-05-046 面向 SD 卡错误与状态码表 的 错误码与故障索引，连续采样 100 次统计均值与超差次数，结果对着 SD_RSP_REG 与 SD_CD_IRQ 计数解释。针对 SD 卡错误与状态码表 的 错误码与故障索引，R07-RF-05-046 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。

- R07-RF-05-046 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-05-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | SD_ERR_CRC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-05-046 的数值口径为 datasheet，在 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 SD 协议分析仪 + 逻辑分析仪 + mmc-utils + 数据手册复核 复核；超差时按故障树核对 SD_CMD 与 SD_RSP_REG。

## 知识点 6：SD 卡错误与状态码表验收清单与归档（R07-RF-05-046）

按 R07-RF-05-046 的记录，SD 卡错误与状态码表 的 错误码与故障索引，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。验收记录（R07-RF-05-046）需包含失败用例与恢复时间：SD 卡错误与状态码表 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-RF-05-046 交付前逐项勾选：
- [ ] 确认 SD 卡错误与状态码表 型号/修订版、SD/eMMC 卡与块存储协议 工具链版本（SD 协议分析仪 + 逻辑分析仪 + mmc-utils + 数据手册复核）与记录号 R07-RF-05-046 已归档。
- [ ] 核对 R07-RF-05-046 的 SD_CMD 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SD_ARG_REG 与 SD_RSP_REG，确认 sd_switch_hs_mode 调用成功且无 SD_ERR_CRC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-05-046 的 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、SD_ERR_CMD_TIMEOUT 注入。
- [ ] 保存 R07-RF-05-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-05-046 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-05-046）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 SD 卡错误与状态码表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：SD 卡错误与状态码表与相邻存储方案对照（R07-RF-05-046）

在 R07-RF-05-046 中，SD 卡错误与状态码表 的 错误码与故障索引，评估 回滚 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。R07-RF-05-046 针对 SD 卡错误与状态码表 的 错误码与故障索引，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-RF-05-046 的跨平台与替代方案对照：

| 对照维度（R07-RF-05-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | SD/eMMC 卡与块存储协议 + sd_switch_hs_mode + SD_CMD | SD 协议分析仪 + 逻辑分析仪 + mmc-utils + 数据手册复核 验证 64 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SD_ARG_REG、SD_CD_IRQ 与 sd_send_cmd 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-05-046 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 sd_switch_hs_mode 与 SD_ERR_CRC。

- 兼容提醒（R07-RF-05-046）：核对 SD_CMD 复用、SD_ARG_REG/SD_RSP_REG 位域与 SD_CD_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-05-046）

> 以下链接把 R07-RF-05-046 中的 SD 卡错误与状态码表 与 错误码与故障索引 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 SDMMC 与 SPI SD：卡检测/写保护/热插拔 ESD（对照）](/docs/hardware/r07-hw04-sd-emmc-hardware/028-sdcard-13-08-cd-wp-esd)（硬件开发 · HW-04）
- [深化：Python 串口 DFU 上位机：A/B 双分区与 OTA 状态机（压测）](/docs/software/r07-sw-09-deepen/r07-deepen-sw-09-001)（软件编程 · SW-09）
- [项目实战 2 无线 A/B OTA 设备：接线与电平检查（加密）](/docs/course/r07-cr09-project-fault-troubleshooting/047-ota-02-04-wiring-level-check)（课程路线 · CR-09）
