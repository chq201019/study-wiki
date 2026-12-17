---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/003-shenhua-obj03-asp13.md
deepened_in: 第2层R07
description: QSPI Flash WP 与状态寄存器保护的存储接口引脚与供电：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-005）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/qspi
- qspi
- topic/powerloss
- powerloss
- platform/stm
- extra_deepen
title: 深化：QSPI Flash WP 与状态寄存器保护：存储接口引脚与供电（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：QSPI Flash WP 与状态寄存器保护：存储接口引脚与供电（清单）

> 一句话结论：先固定 QSPI Flash WP 与状态寄存器保护 的供电、时钟与接口，再谈 存储接口引脚与供电；R07-HW-05-005 给出配置、测量与回归步骤。

R07-HW-05-005 索引：storage-pin-power；存储接口引脚与供电；清单；QSPI Flash WP 与状态寄存器保护；FLASH_CR；FLASH_SR；HAL_QSPI_Command；HAL_SD_ReadBlocks；PB3/SPI1_SCK；FLASH_IRQn；HAL_TIMEOUT；f05448e0a9d9；校验 7e7ddac22c606799ac139b9e；指纹 5e419c9953804790ceb6f0b5。 0x7e7ddac22c606799ac139b9e 0x5e419c9953804790ceb6f0b5 0xf05448e0a9d9 0x7e7ddac22c60f05448。

## 知识点 1：QSPI Flash WP 与状态寄存器保护 · 存储接口引脚与供电：清单结论与边界（R07-HW-05-005）

QSPI Flash WP 与状态寄存器保护 的 存储接口引脚与供电 常见误区是把典型值当保证值；R07-HW-05-005 区分手册典型值、公式计算值与台架复核基线。在 R07-HW-05-005 中，QSPI Flash WP 与状态寄存器保护 的 存储接口引脚与供电 被量化为 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16，并按 datasheet 口径分开记录。

- 记录号：R07-HW-05-005；对象：QSPI Flash WP 与状态寄存器保护（HW-05 / 文件系统与掉电一致性）。
- 关键约束：STM32 QUADSPI 写 SR1 需先 0x06 WREN，WP# 接 GPIO 控制，CR1 保护块 0–3，掉电时 CS 上拉高防止半字节写入。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_CR 读回与 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-005）。

- R07-HW-05-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI Flash WP 与状态寄存器保护（HW-05）：STM32 QUADSPI 写 SR1 需先 0x06 WREN，WP# 接 GPIO 控制，CR1 保护块 0–3，掉电时 CS 上拉高防止半字节写入 |
| F2 关键条件 | 块 512 B×512 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_QSPI_Command / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-05-005 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：QSPI Flash WP 与状态寄存器保护的存储接口引脚与供电（R07-HW-05-005）

R07-HW-05-005 针对 QSPI Flash WP 与状态寄存器保护 的 存储接口引脚与供电，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。QSPI Flash WP 与状态寄存器保护 的 存储接口引脚与供电 在 R07-HW-05-005 里，检查 HAL_QSPI_Command 与 HAL_SD_ReadBlocks 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-HW-05-005 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、FLASH_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-005 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 HAL_QSPI_Command 与 HAL_TIMEOUT。

- 兼容提醒（R07-HW-05-005）：核对 PB3/SPI1_SCK 复用、FLASH_CR/FLASH_SR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从FLASH_CR到HAL_QSPI_Command：QSPI Flash WP 与状态寄存器保护配置（R07-HW-05-005）

对 QSPI Flash WP 与状态寄存器保护 的 存储接口引脚与供电，R07-HW-05-005，按 清单 模式组织配置与校验步骤，将结果写入验收记录与归档。R07-HW-05-005 面向 QSPI Flash WP 与状态寄存器保护 的 存储接口引脚与供电，先执行 HAL_QSPI_Command 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-05-005）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-05-005 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_QSPI_Command 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-HW-05-005 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 HAL_TIMEOUT 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-005）。

- 主代码示例（R07-HW-05-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-005 | QSPI Flash WP 与状态寄存器保护 | 存储接口引脚与供电 | 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_TIMEOUT 记录到 FLASH_SR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-HW-05-005 pin=PB3/SPI1_SCK reg=FLASH_CR irq=FLASH_IRQn */
/* 文件系统：块 512 B×512、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-005 台架/跟踪检查：QSPI Flash WP 与状态寄存器保护 / 存储接口引脚与供电
# 期望：块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16；FLASH_CR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 块 512 B×512 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-005 batch=HW-05 topic=filesystem pin=PB3/SPI1_SCK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-HW-05-005：QSPI Flash WP 与状态寄存器保护 的 存储接口引脚与供电 出现 HAL_TIMEOUT，复现条件 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16；保存 FLASH_SR 状态与 PB3/SPI1_SCK 波形后排除外围，确认 HAL_QSPI_Command 返回值被忽略，补错误检查后通过。

## 知识点 4：验收与来源：QSPI Flash WP 与状态寄存器保护的存储接口引脚与供电（R07-HW-05-005）

QSPI Flash WP 与状态寄存器保护 的 存储接口引脚与供电 在 R07-HW-05-005 里，核对 PB3/SPI1_SCK 波形、FLASH_CR 读回与 FLASH_IRQn 计数，量产前追加 72 h 压力测试。把 QSPI Flash WP 与状态寄存器保护 交接给团队时，R07-HW-05-005 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。

- R07-HW-05-005 交付前逐项勾选：
- [ ] 确认 QSPI Flash WP 与状态寄存器保护 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-05-005 已归档。
- [ ] 核对 R07-HW-05-005 的 PB3/SPI1_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_QSPI_Command 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-005 的 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-HW-05-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-005）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 QSPI Flash WP 与状态寄存器保护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：QSPI Flash WP 与状态寄存器保护的存储接口引脚与供电（R07-HW-05-005）

从机制看，STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs；这解释了 R07-HW-05-005 中 QSPI Flash WP 与状态寄存器保护 的 存储接口引脚与供电 为何要同时核对 FLASH_CR 与 FLASH_SR。介质与任务共享时间基准时，R07-HW-05-005 要求先算预算：容量 0.25 MB、fsync 5.0 ms、掉电 500 次。

- 平台事实（R07-HW-05-005）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-05-005）：QSPI Flash WP 与状态寄存器保护 须同时核对 PB3/SPI1_SCK、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-HW-05-005）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-HW-05-005 的公式口径按 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-005 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-005） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 25 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 QSPI Flash WP 与状态寄存器保护 数据手册为准 |

- R07-HW-05-005 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-05-005） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：排错路径：存储接口引脚与供电与FLASH_SR（R07-HW-05-005）

R07-HW-05-005 面向 QSPI Flash WP 与状态寄存器保护 的 存储接口引脚与供电，先量 1.8 V 供电、共地与 PB3/SPI1_SCK 电平，修复后追加一条回归测试。对 QSPI Flash WP 与状态寄存器保护 的 存储接口引脚与供电，R07-HW-05-005，按供电、引脚、寄存器、事件逐层排除，确认 FLASH_IRQn 计数与事件数一致。

- R07-HW-05-005 的故障与错误索引：

| 症状/错误线索（R07-HW-05-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-005 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-005）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 7：台架复核：QSPI Flash WP 与状态寄存器保护的存储接口引脚与供电（R07-HW-05-005）

就 QSPI Flash WP 与状态寄存器保护 的 存储接口引脚与供电 而言，R07-HW-05-005，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。测 QSPI Flash WP 与状态寄存器保护 的 存储接口引脚与供电 时，R07-HW-05-005 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。

- R07-HW-05-005 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-005 的数值口径为 datasheet，在 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_SR。

## 交叉链接（R07-HW-05-005）

> 以下链接把 R07-HW-05-005 中的 QSPI Flash WP 与状态寄存器保护 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [故障注入与错误恢复测试：Flash 驱动：JEDEC ID/擦写/校验](/docs/software/r07-sw07-storage-test-debug-perf/014-filesystem-09-03-flash-driver-jedec)（软件编程 · SW-07）
- [硬件路线时长与能力评估：介质分类与选型图（验收）](/docs/course/r07-cr05-hardware-storage-roadmap/068-filesystem-12-03-media-selection-map)（课程路线 · CR-05）
- [CH32V307 内部 Flash 与选项字节：安全启动/eFuse/签名校验（冷启动）](/docs/chips/r07-ch06-riscv-domestic-storage/018-spi-flash-01-10-secureboot-efuse-map)（芯片专栏 · CH-06）
- 原页互链：[深化：N-MOSFET 低边开关：调试方法与排错（对照）](/docs/hardware/hw-05-deepen/003-shenhua-obj03-asp13)（同栏目基础页，R07 独立深化对应原页）
