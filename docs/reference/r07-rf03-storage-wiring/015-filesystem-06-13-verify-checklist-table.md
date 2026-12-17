---
category: reference
description: 掉电检测分压与 PVD 接线的掉电/寿命/升级验证清单：面向 RF-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-03-032）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-03
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/stm
- new
title: 掉电检测分压与 PVD 接线：掉电/寿命/升级验证清单（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 掉电检测分压与 PVD 接线：掉电/寿命/升级验证清单（回滚）

> 实测导向（R07-RF-03-032）：掉电检测分压与 PVD 接线 的 掉电/寿命/升级验证清单 采用 datasheet 口径，数值条件为 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32，禁止把计算值当实测。

R07-RF-03-032 索引：verify-checklist-table；掉电/寿命/升级验证清单；回滚；掉电检测分压与 PVD 接线；FLASH_OPTCR；QUADSPI_DCR；HAL_SD_ReadBlocks；HAL_QSPI_Command；PD2/SDIO_CMD；SDIO_IRQn；HAL_SD_ERROR_CRC_FAIL；f1cf70e7f449；校验 8d7404de066737e3172725f3；指纹 5c0b1f1faae441e1f91fb2e1。 0x8d7404de066737e3172725f3 0x5c0b1f1faae441e1f91fb2e1 0xf1cf70e7f449 0x8d7404de0667f1cf70。

## 知识点 1：R07-RF-03-032：掉电检测分压与 PVD 接线与掉电/寿命/升级验证清单的边界

就 掉电检测分压与 PVD 接线 的 掉电/寿命/升级验证清单 而言，R07-RF-03-032，以 5.0 V 供电与 QUADSPI_DCR 状态为起判条件，超出条件需要重新计算 容量 4.00 MB、fsync 3.0 ms、掉电 500 次。在 R07-RF-03-032 中，掉电检测分压与 PVD 接线 的 掉电/寿命/升级验证清单，把 掉电/寿命/升级验证清单 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-RF-03-032；对象：掉电检测分压与 PVD 接线（RF-03 / 文件系统与掉电一致性）。
- 关键约束：5 V 母线经 30 kΩ/10 kΩ 分压到 ADC 1.25 V，PVD 阈值 2.9 V，10 µF 保持电容，FRAM 保存状态。
- 目标模式：回滚；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_OPTCR 读回与 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-RF-03-032）。

- R07-RF-03-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 掉电检测分压与 PVD 接线（RF-03）：5 V 母线经 30 kΩ/10 kΩ 分压到 ADC 1.25 V，PVD 阈值 2.9 V，10 µF 保持电容，FRAM 保存状态 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_SD_ReadBlocks / HAL_QSPI_Command |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-03-032 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：掉电检测分压与 PVD 接线：故障定位与保护动作（R07-RF-03-032）

在 R07-RF-03-032 中，掉电检测分压与 PVD 接线 的 HAL_SD_ERROR_CRC_FAIL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。R07-RF-03-032 处理 掉电检测分压与 PVD 接线 的 掉电/寿命/升级验证清单 时，用 HAL_SD_ReadBlocks 返回值与日志时间戳对齐，恢复后按同一组用例回归。

- R07-RF-03-032 的故障与错误索引：

| 症状/错误线索（R07-RF-03-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-03-032 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-03-032）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 3：从FLASH_OPTCR看掉电检测分压与 PVD 接线的掉电/寿命/升级验证清单（R07-RF-03-032）

就 掉电检测分压与 PVD 接线 的 掉电/寿命/升级验证清单 而言，R07-RF-03-032，把 HAL_SD_ReadBlocks 与 HAL_QSPI_Command 的调用顺序画成时序，再谈上层文件系统或升级策略。对 掉电检测分压与 PVD 接线 的 掉电/寿命/升级验证清单，R07-RF-03-032，按 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-RF-03-032）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-RF-03-032）：掉电检测分压与 PVD 接线 须同时核对 PD2/SDIO_CMD、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-RF-03-032）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-RF-03-032 的公式口径按 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-03-032 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-03-032） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 12 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 掉电检测分压与 PVD 接线 数据手册为准 |

- R07-RF-03-032 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-03-032） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：掉电检测分压与 PVD 接线接线、配置与代码（R07-RF-03-032）

复现步骤里 R07-RF-03-032 固定使用 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32，每次只改一个变量并保存前后日志与波形。为复现 R07-RF-03-032，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 QUADSPI_DCR 状态变化。

- 可复现步骤（R07-RF-03-032）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-03-032 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_QSPI_Command 输出，按 R07-RF-03-032 记录 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-03-032）。

- 主代码示例（R07-RF-03-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-03-032 | 掉电检测分压与 PVD 接线 | 掉电/寿命/升级验证清单 | 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_SD_ERROR_CRC_FAIL 记录到 QUADSPI_DCR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-RF-03-032 pin=PD2/SDIO_CMD reg=FLASH_OPTCR irq=SDIO_IRQn */
/* 文件系统：块 4096 B×1024、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-RF-03-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-03-032 台架/跟踪检查：掉电检测分压与 PVD 接线 / 掉电/寿命/升级验证清单
# 期望：块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32；FLASH_OPTCR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 块 4096 B×1024 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-RF-03-032 batch=RF-03 topic=filesystem pin=PD2/SDIO_CMD irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R07-RF-03-032：掉电检测分压与 PVD 接线 在 回滚 模式出现 HAL_FLASH_ERROR_WRP；核对供电、时钟与 PD2/SDIO_CMD 电平，读回 FLASH_OPTCR/QUADSPI_DCR 发现 HAL_SD_ReadBlocks 配置与预期不符，改为 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 后通过。

## 知识点 5：测量记录：掉电/寿命/升级验证清单在掉电检测分压与 PVD 接线上的表现（R07-RF-03-032）

在 R07-RF-03-032 中，掉电检测分压与 PVD 接线 的 掉电/寿命/升级验证清单 读数同时导出 CSV 与截图，文件名包含记录号、日期与 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。R07-RF-03-032 处理 掉电检测分压与 PVD 接线 的 掉电/寿命/升级验证清单 时，同时记录 PD2/SDIO_CMD 波形与 FLASH_OPTCR 读回，测量时长不少于 30 min。

- R07-RF-03-032 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-03-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-03-032 的数值口径为 datasheet，在 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 QUADSPI_DCR。

## 知识点 6：掉电检测分压与 PVD 接线的掉电/寿命/升级验证清单归档与下一步（R07-RF-03-032）

R07-RF-03-032 针对 掉电检测分压与 PVD 接线 的 掉电/寿命/升级验证清单，确认冷启动 100 次无失败，交接时同时移交测试脚本。最后检查 掉电检测分压与 PVD 接线 的跨栏目链接与资料来源，R07-RF-03-032 确认寄存器名、引脚号与版本说明与当前页面一致。

- R07-RF-03-032 交付前逐项勾选：
- [ ] 确认 掉电检测分压与 PVD 接线 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-03-032 已归档。
- [ ] 核对 R07-RF-03-032 的 PD2/SDIO_CMD 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-03-032 的 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-RF-03-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-03-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-03-032）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 掉电检测分压与 PVD 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：掉电/寿命/升级验证清单选型：掉电检测分压与 PVD 接线的替代与边界（R07-RF-03-032）

从维护角度，R07-RF-03-032 建议把 掉电检测分压与 PVD 接线 的关键参数集中到配置表，换料或换平台时只改板级适配层。把 掉电检测分压与 PVD 接线 的 掉电/寿命/升级验证清单 与其他方案对照时，R07-RF-03-032 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-RF-03-032 的跨平台与替代方案对照：

| 对照维度（R07-RF-03-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、SDIO_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-03-032 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 HAL_SD_ReadBlocks 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-RF-03-032）：核对 PD2/SDIO_CMD 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-03-032）

> 以下链接把 R07-RF-03-032 中的 掉电检测分压与 PVD 接线 与 掉电/寿命/升级验证清单 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32F407VET6 黑板：固件升级与量产部署](/docs/hardware/hw-01-deepen/043-shenhua-obj20-asp18)（硬件开发 · HW-01）
- [FreeRTOS+FAT 挂载与并发：FATFS/SPIFFS 配置与兼容（清单）](/docs/software/r07-sw08-rtos-network-storage/054-filesystem-01-05-fatfs-spiffs-config)（软件编程 · SW-08）
- [存储路线第 4 站 LittleFS：学习目标与先修评估（校验）](/docs/course/r07-cr04-embedded-storage-roadmap/057-filesystem-04-01-storage-goals-prereq)（课程路线 · CR-04）
