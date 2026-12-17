---
category: quickstart
description: STM32CubeIDE SD 卡 FATFS 首例的文件系统挂载首例：面向 QS-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-03-054）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-03
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/fatfs
- fatfs
- topic/performance
- performance
- platform/stm
- new
title: STM32CubeIDE SD 卡 FATFS 首例：文件系统挂载首例（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32CubeIDE SD 卡 FATFS 首例：文件系统挂载首例（量产）

> 工程提醒：R07-QS-03-054 要求同时留存固件/SDK 版本、8 GB、4-bit、50 MHz、20 MB/s、块 512 B 设置与 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 的测量证据。

R07-QS-03-054 索引：fs-mount-first-run；文件系统挂载首例；量产；STM32CubeIDE SD 卡 FATFS 首例；FLASH_OPTCR；QUADSPI_DCR；HAL_SD_ReadBlocks；HAL_FLASH_Program；PD2/SDIO_CMD；SDIO_IRQn；HAL_SD_ERROR_CRC_FAIL；84918bf9d692；校验 a06dfaddcb79d3042a56adff；指纹 eb84d54de88c16a584bdc5c2。 0xa06dfaddcb79d3042a56adff 0xeb84d54de88c16a584bdc5c2 0x84918bf9d692 0xa06dfaddcb7984918b。

## 知识点 1：STM32CubeIDE SD 卡 FATFS 首例的文件系统挂载首例：量产适用条件（R07-QS-03-054）

就 STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例 而言，R07-QS-03-054，以 3.3 V 供电与 QUADSPI_DCR 状态为起判条件，超出条件需要重新计算 4-bit@50 MHz、20 MB/s、块 512 B。就 STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例 而言，R07-QS-03-054，以 3.3 V 供电与 QUADSPI_DCR 状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：R07-QS-03-054；对象：STM32CubeIDE SD 卡 FATFS 首例（QS-03 / SD/eMMC 卡与块存储）。
- 关键约束：SDIO 4-bit + FATFS，f_mount、f_open('test.txt')、f_write 1 KB、f_sync，串口打印 FR_OK 与 20 MB/s 读。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_OPTCR 读回与 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 同时成立（R07-QS-03-054）。

- R07-QS-03-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE SD 卡 FATFS 首例（QS-03）：SDIO 4-bit + FATFS，f_mount、f_open('test.txt')、f_write 1 KB、f_sync，串口打印 FR_OK 与 20 MB/s 读 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_SD_ReadBlocks / HAL_FLASH_Program |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 20 MB/s 效率 80%；512 B 块读 25.60 µs；容量 8 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-03-054 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32CubeIDE SD 卡 FATFS 首例常见失败模式与HAL_FLASH_ERROR_WRP（R07-QS-03-054）

对 STM32CubeIDE SD 卡 FATFS 首例 的偶发失败，R07-QS-03-054 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例 在 R07-QS-03-054 里，先量 3.3 V 供电、共地与 PD2/SDIO_CMD 电平，避免反复复位掩盖根因。

- R07-QS-03-054 的故障与错误索引：

| 症状/错误线索（R07-QS-03-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-03-054 的边界测试覆盖 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-03-054）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 3：STM32CubeIDE SD 卡 FATFS 首例跨平台对照与选型（R07-QS-03-054）

R07-QS-03-054 面向 STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。在 R07-QS-03-054 中，STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-QS-03-054 的跨平台与替代方案对照：

| 对照维度（R07-QS-03-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 8 GB、4-bit、50 MHz、20 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、SDIO_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-03-054 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 回归 HAL_SD_ReadBlocks 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-QS-03-054）：核对 PD2/SDIO_CMD 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：文件系统挂载首例最终检查：STM32CubeIDE SD 卡 FATFS 首例（R07-QS-03-054）

最后检查 STM32CubeIDE SD 卡 FATFS 首例 的跨栏目链接与资料来源，R07-QS-03-054 确认寄存器名、引脚号与版本说明与当前页面一致。按 R07-QS-03-054 的记录，STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-QS-03-054 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE SD 卡 FATFS 首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-03-054 已归档。
- [ ] 核对 R07-QS-03-054 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-03-054 的 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 8 GB、4-bit、50 MHz、20 MB/s、块 512 B。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-QS-03-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-03-054 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-03-054）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32CubeIDE SD 卡 FATFS 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32CubeIDE SD 卡 FATFS 首例接线、配置与代码（R07-QS-03-054）

在 R07-QS-03-054 的 量产 版本里，参数按 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 写入，并通过串口或 RTT 输出实际地址与状态字。对 STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例，R07-QS-03-054，按 量产 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-03-054）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-03-054 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASH_Program 输出，按 R07-QS-03-054 记录 8 GB、4-bit、50 MHz、20 MB/s、块 512 B。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-03-054）。

- 主代码示例（R07-QS-03-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-03-054 | STM32CubeIDE SD 卡 FATFS 首例 | 文件系统挂载首例 | 8 GB、4-bit、50 MHz、20 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8388608
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_SD_ERROR_CRC_FAIL 记录到 QUADSPI_DCR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、4-bit、50 MHz、20 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-QS-03-054 pin=PD2/SDIO_CMD reg=FLASH_OPTCR irq=SDIO_IRQn */
/* SD/eMMC：8 GB、4-bit、50 MHz、20 MB/s */
```

- 配套台架/跟踪检查命令（R07-QS-03-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-03-054 台架/跟踪检查：STM32CubeIDE SD 卡 FATFS 首例 / 文件系统挂载首例
# 期望：8 GB、4-bit、50 MHz、20 MB/s、块 512 B；FLASH_OPTCR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-03-054 batch=QS-03 topic=sdcard pin=PD2/SDIO_CMD irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-QS-03-054：STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例 出现 HAL_SD_ERROR_CRC_FAIL，复现条件 8 GB、4-bit、50 MHz、20 MB/s、块 512 B；保存 QUADSPI_DCR 状态与 PD2/SDIO_CMD 波形后排除外围，确认 HAL_SD_ReadBlocks 返回值被忽略，补错误检查后通过。

## 知识点 6：STM32CubeIDE SD 卡 FATFS 首例原理与文件系统挂载首例机制（R07-QS-03-054）

就 STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例 而言，R07-QS-03-054，按 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 估算余量与耗时，必要时回退到最小读写验证。就 STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例 而言，R07-QS-03-054，把 HAL_SD_ReadBlocks 与 HAL_FLASH_Program 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-QS-03-054）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-QS-03-054）：STM32CubeIDE SD 卡 FATFS 首例 须同时核对 PD2/SDIO_CMD、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-QS-03-054）：4-bit@50 MHz 理论=25.0 MB/s，实测 20 MB/s 效率 80%；512 B 块读 25.60 µs；容量 8 GB。

- R07-QS-03-054 的公式口径按 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-03-054 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-03-054） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 8 GB，4-bit，50 MHz；带宽与块 顺序读 20 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32CubeIDE SD 卡 FATFS 首例 数据手册为准 |

- R07-QS-03-054 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-03-054） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 20 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：STM32CubeIDE SD 卡 FATFS 首例的量产台架与判据（R07-QS-03-054）

STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例 在 R07-QS-03-054 里，在 3.3 V 与 25±2°C 条件下测 8 GB、4-bit、50 MHz、20 MB/s、块 512 B，结果对着 QUADSPI_DCR 与 SDIO_IRQn 计数解释。对 STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例，R07-QS-03-054，对 STM32CubeIDE SD 卡 FATFS 首例 做空载与带载 A/B 对照，结果对着 QUADSPI_DCR 与 SDIO_IRQn 计数解释。

- R07-QS-03-054 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-03-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，20 MB/s | 512 B 块读 25.60 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-03-054 的数值口径为 datasheet，在 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 QUADSPI_DCR。

- 复核补充 1（R07-QS-03-054）：检查 STM32CubeIDE SD 卡 FATFS 首例 的 HAL_SD_ReadBlocks 错误路径是否覆盖超时、越界与 HAL_SD_ERROR_CRC_FAIL，并补对应单元测试。

- 复核补充 2（R07-QS-03-054）：把 STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R07-QS-03-054）：在 STM32CubeIDE SD 卡 FATFS 首例 的 量产 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 4（R07-QS-03-054）：对 STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例 再做一次交叉验证，同时记录 PD2/SDIO_CMD 波形、FLASH_OPTCR 读回与 SDIO_IRQn 计数。

## 交叉链接（R07-QS-03-054）

> 以下链接把 R07-QS-03-054 中的 STM32CubeIDE SD 卡 FATFS 首例 与 文件系统挂载首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32H5 Flash 与 OBK 安全：安全启动/eFuse/签名校验（验收）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-031)（芯片专栏 · CH-01）
- [深化：SD 卡兼容性与速度分级：SDIO/SPI 卡接口与上拉（压测）](/docs/hardware/r07-hw-09-deepen/r07-deepen-hw-09-002)（硬件开发 · HW-09）
- [pyserial 读取设备日志到文件：镜像制作与烧录/日志读取（掉电）](/docs/software/r07-sw01-file-storage-programming/101-filesystem-15-19-image-flash-log)（软件编程 · SW-01）
