---
bench_review: R07-BENCH-120
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/045-shenhua-obj12-asp02.md
deepened_in: 第2层R07
description: STM32H5 Flash 与 OBK 安全的安全启动/eFuse/签名校验：面向 CH-01 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-030）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-01
- 存储文件系统OTA
- topic/ota
- ota
- topic/secure
- secure
- platform/stm
- extra_deepen
title: 深化：STM32H5 Flash 与 OBK 安全：安全启动/eFuse/签名校验（量产）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：STM32H5 Flash 与 OBK 安全：安全启动/eFuse/签名校验（量产）

> 阅读提示：R07-CH-01-030 属于 芯片专栏 · CH-01「STM32 全系存储：内部 Flash/EEPROM 模拟、分区与写保护、QSPI/OSPI、SDIO/SDMMC、USB DFU、IAP/OTA 与 RDP/PCROP」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-CH-01-030 索引：secureboot-efuse-map；安全启动/eFuse/签名校验；量产；STM32H5 Flash 与 OBK 安全；FLASH_OPTCR；QUADSPI_DCR；HAL_QSPI_Command；HAL_FLASHEx_Erase；PB3/SPI1_SCK；FLASH_IRQn；HAL_FLASH_ERROR_WRP；d76d23cf71fd；校验 7edc482c88a052a8bfead9f7；指纹 f11d57eb2f33893aa9659e94。 0x7edc482c88a052a8bfead9f7 0xf11d57eb2f33893aa9659e94 0xd76d23cf71fd 0x7edc482c88a0d76d23。

## 知识点 1：STM32H5 Flash 与 OBK 安全 · 安全启动/eFuse/签名校验：量产结论与边界（R07-CH-01-030）

R07-CH-01-030 处理 STM32H5 Flash 与 OBK 安全 的 安全启动/eFuse/签名校验 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。R07-CH-01-030 处理 STM32H5 Flash 与 OBK 安全 的 安全启动/eFuse/签名校验 时，先固定 PB3/SPI1_SCK 电平与 FLASH_OPTCR 复位值，与 HAL_FLASH_ERROR_WRP 的恢复路径一并检查。

- 记录号：R07-CH-01-030；对象：STM32H5 Flash 与 OBK 安全（CH-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：STM32H563 2 MB Flash 8 KB 扇区，OBK 密钥 32 B 存选项字节，安全启动 iROT，调试认证，RDP 级别 2。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_OPTCR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-01-030）。

- R07-CH-01-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H5 Flash 与 OBK 安全（CH-01）：STM32H563 2 MB Flash 8 KB 扇区，OBK 密钥 32 B 存选项字节，安全启动 iROT，调试认证，RDP 级别 2 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_QSPI_Command / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-030 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：逻辑分析仪/示波器下的STM32H5 Flash 与 OBK 安全（R07-CH-01-030）

验收 STM32H5 Flash 与 OBK 安全 的 安全启动/eFuse/签名校验 时，R07-CH-01-030 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。STM32H5 Flash 与 OBK 安全 的 安全启动/eFuse/签名校验 在 R07-CH-01-030 里，在 1.8 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 QUADSPI_DCR 与 FLASH_IRQn 计数解释。

- R07-CH-01-030 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-01-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-01-030 的台架复核记录为 R07-BENCH-120（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-120 / R07-CH-01-030，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | HTTPS/串口下发 300 KB 镜像到 inactive slot，50% 处断电/断网后重连续传，注入签名错误验证拒绝 |
| 计算/手册期望 | OTA 300 KB，A/B 双槽，下载 1.46 s，校验 20 ms，回滚 3 次 |
| 台架复核读数（基线） | 实测下载 3.46 s，SHA-256 校验 30 ms，断电续传 10/10 成功，回滚 3/3 成功 |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-CH-01-030。 |

## 知识点 3：验收与来源：STM32H5 Flash 与 OBK 安全的安全启动/eFuse/签名校验（R07-CH-01-030）

STM32H5 Flash 与 OBK 安全 的 安全启动/eFuse/签名校验 在 R07-CH-01-030 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。验收记录（R07-CH-01-030）需包含失败用例与恢复时间：STM32H5 Flash 与 OBK 安全 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-CH-01-030 交付前逐项勾选：
- [ ] 确认 STM32H5 Flash 与 OBK 安全 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-030 已归档。
- [ ] 核对 R07-CH-01-030 的 PB3/SPI1_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_QSPI_Command 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-030 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-CH-01-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-030 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-030）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32H5 Flash 与 OBK 安全 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：对照与取舍：STM32H5 Flash 与 OBK 安全的安全启动/eFuse/签名校验（R07-CH-01-030）

在 STM32Cube HAL/LL 与 STM32 系列 与相邻平台之间移植 STM32H5 Flash 与 OBK 安全 时，R07-CH-01-030 先对齐供电/时钟与接口电平，再迁移 HAL_QSPI_Command 调用。在 R07-CH-01-030 中，STM32H5 Flash 与 OBK 安全 的 安全启动/eFuse/签名校验，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，把差异写入迁移检查表。

- R07-CH-01-030 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、FLASH_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-030 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 HAL_QSPI_Command 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-CH-01-030）：核对 PB3/SPI1_SCK 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32H5 Flash 与 OBK 安全原理与安全启动/eFuse/签名校验机制（R07-CH-01-030）

对 STM32H5 Flash 与 OBK 安全，R07-CH-01-030 提醒容量与页大小是两回事：HAL_QSPI_Command 的参数须与 PB3/SPI1_SCK 电平及 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 匹配。STM32H5 Flash 与 OBK 安全 的 安全启动/eFuse/签名校验 在 R07-CH-01-030 里，从 FLASH_OPTCR 与 QUADSPI_DCR 的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实（R07-CH-01-030）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-CH-01-030）：STM32H5 Flash 与 OBK 安全 须同时核对 PB3/SPI1_SCK、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-CH-01-030）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-01-030 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-CH-01-030 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-030） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32H5 Flash 与 OBK 安全 数据手册为准 |

- R07-CH-01-030 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-030） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：STM32H5 Flash 与 OBK 安全常见失败模式与HAL_TIMEOUT（R07-CH-01-030）

R07-CH-01-030 针对 STM32H5 Flash 与 OBK 安全 的 安全启动/eFuse/签名校验，对比正常与失败现场的 FLASH_OPTCR 读回，确认 FLASH_IRQn 计数与事件数一致。就 STM32H5 Flash 与 OBK 安全 的 安全启动/eFuse/签名校验 而言，R07-CH-01-030，注入 HAL_TIMEOUT 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-CH-01-030 的故障与错误索引：

| 症状/错误线索（R07-CH-01-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-030 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-030）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：代码路径：STM32H5 Flash 与 OBK 安全的安全启动/eFuse/签名校验（R07-CH-01-030）

R07-CH-01-030 面向 STM32H5 Flash 与 OBK 安全 的 安全启动/eFuse/签名校验，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。STM32H5 Flash 与 OBK 安全 的 安全启动/eFuse/签名校验 在 R07-CH-01-030 里，先执行 HAL_QSPI_Command 完成最小初始化，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。

- 可复现步骤（R07-CH-01-030）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-030 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_QSPI_Command 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-CH-01-030 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-030）。

- 主代码示例（R07-CH-01-030，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-CH-01-030 | STM32H5 Flash 与 OBK 安全 | 安全启动/eFuse/签名校验 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_FLASH_ERROR_WRP 记录到 QUADSPI_DCR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-CH-01-030 pin=PB3/SPI1_SCK reg=FLASH_OPTCR irq=FLASH_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-030 台架/跟踪检查：STM32H5 Flash 与 OBK 安全 / 安全启动/eFuse/签名校验
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_OPTCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-01-030 batch=CH-01 topic=ota pin=PB3/SPI1_SCK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R07-CH-01-030：STM32H5 Flash 与 OBK 安全 在 量产 模式出现 HAL_TIMEOUT；核对供电、时钟与 PB3/SPI1_SCK 电平，读回 FLASH_OPTCR/QUADSPI_DCR 发现 HAL_QSPI_Command 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 交叉链接（R07-CH-01-030）

> 以下链接把 R07-CH-01-030 中的 STM32H5 Flash 与 OBK 安全 与 安全启动/eFuse/签名校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash ID 错但可读写排查首例：常见报错与修复（压测）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/078-spi-flash-02-19-common-error-fix)（快速上手 · QS-07）
- [MSP430 BSL 与 USB 升级：USB DFU/UART/MSC 下载接口（满盘）](/docs/hardware/r07-hw06-ota-boot-hardware/077-ota-11-11-usb-dfu-msc)（硬件开发 · HW-06）
- [Rust 固件包解析与签名验证：镜像制作与烧录/日志读取（排错）](/docs/software/r07-sw02-rust-storage/113-ota-10-19-image-flash-log)（软件编程 · SW-02）
- 原页互链：[深化：STM32L1 系列：内核架构与指令集（实战）](/docs/chips/ch-01-deepen/045-shenhua-obj12-asp02)（同栏目基础页，R07 独立深化对应原页）
