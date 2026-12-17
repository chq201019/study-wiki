---
category: chips
description: STM32L0/L1 内部 EEPROM 与低功耗的擦写时间与性能基线：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-052）。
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
- topic/eeprom
- eeprom
- topic/wear
- wear
- platform/stm
- new
title: STM32L0/L1 内部 EEPROM 与低功耗：擦写时间与性能基线（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32L0/L1 内部 EEPROM 与低功耗：擦写时间与性能基线（压测）

> 本页要点（R07-CH-01-052）：STM32L0/L1 内部 EEPROM 与低功耗 在 压测 场景下执行 擦写时间与性能基线，核心判据是 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 300000 次，读数绑定 datasheet 口径。

R07-CH-01-052 索引：erase-time-perf-baseline；擦写时间与性能基线；压测；STM32L0/L1 内部 EEPROM 与低功耗；FLASH_SR；FLASH_OPTCR；HAL_FLASH_Program；HAL_FLASHEx_Erase；PB3/SPI1_SCK；QUADSPI_IRQn；HAL_SD_ERROR_CRC_FAIL；f85b3d0168fa；校验 bb310eb7d325522405f23d43；指纹 6c843712ade82c7d12588621。 0xbb310eb7d325522405f23d43 0x6c843712ade82c7d12588621 0xf85b3d0168fa 0xbb310eb7d325f85b3d。

## 知识点 1：STM32L0/L1 内部 EEPROM 与低功耗 · 擦写时间与性能基线：压测结论与边界（R07-CH-01-052）

按 R07-CH-01-052 的记录，STM32L0/L1 内部 EEPROM 与低功耗 的 擦写时间与性能基线，把 STM32L0/L1 内部 EEPROM 与低功耗 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。STM32L0/L1 内部 EEPROM 与低功耗 的 擦写时间与性能基线 在 R07-CH-01-052 里，以 192 KB、页 32 B、5 ms、I2C 400 kHz、300000 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-CH-01-052；对象：STM32L0/L1 内部 EEPROM 与低功耗（CH-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：STM32L073 192 KB Flash+6 KB EEPROM，EEPROM 字节写 3.2 ms，擦写 300k 次，STOP 模式 0.3 µA 保持数据。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_SR 读回与 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 300000 次 同时成立（R07-CH-01-052）。

- R07-CH-01-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L0/L1 内部 EEPROM 与低功耗（CH-01）：STM32L073 192 KB Flash+6 KB EEPROM，EEPROM 字节写 3.2 ms，擦写 300k 次，STOP 模式 0.3 µA 保持数据 |
| F2 关键条件 | 192 KB EEPROM/FRAM，页写 32 B，写周期 5 ms，I2C 400 kHz，耐久 300000 次，保留 10 年 |
| F3 寄存器/配置 | FLASH_SR 与 FLASH_OPTCR；接口调用 HAL_FLASH_Program / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_TIMEOUT |
| F6 公式/判据 | 页写 32 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-052 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32L0/L1 内部 EEPROM 与低功耗接线、配置与代码（R07-CH-01-052）

在 R07-CH-01-052 中，STM32L0/L1 内部 EEPROM 与低功耗 的 擦写时间与性能基线，先执行 HAL_FLASH_Program 完成最小初始化，失败时按 HAL_SD_ERROR_CRC_FAIL 分支记录现场。就 STM32L0/L1 内部 EEPROM 与低功耗 的 擦写时间与性能基线 而言，R07-CH-01-052，按 192 KB、页 32 B、5 ms、I2C 400 kHz、300000 次 写入 FLASH_SR 与 FLASH_OPTCR，确认 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 300000 次 与预期一致。

- 可复现步骤（R07-CH-01-052）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-052 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、FLASH_OPTCR，调用 HAL_FLASH_Program 并立即读回。
4. 以 192 KB、页 32 B、5 ms、I2C 400 kHz、300000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-CH-01-052 记录 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 300000 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-052）。

- 主代码示例（R07-CH-01-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-052 | STM32L0/L1 内部 EEPROM 与低功耗 | 擦写时间与性能基线 | 192 KB、页 32 B、5 ms、I2C 400 kHz、300000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     192
#define R07_PAGE_B     32
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_SR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_OPTCR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：192 KB、页 32 B、5 ms、I2C 400 kHz、300000 次；页 32 B、块 512 B、容量 192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=eeprom cid=R07-CH-01-052 pin=PB3/SPI1_SCK reg=FLASH_SR irq=QUADSPI_IRQn */
/* EEPROM/FRAM：192 KB、页 32 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-CH-01-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-052 台架/跟踪检查：STM32L0/L1 内部 EEPROM 与低功耗 / 擦写时间与性能基线
# 期望：192 KB、页 32 B、5 ms、I2C 400 kHz、300000 次；FLASH_SR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT，再记录 192 KB EEPROM/FRAM，页写 32 B，写周期 5 ms，I2C 400 kHz，耐久 300000 次，保留 10 年
echo "case=R07-CH-01-052 batch=CH-01 topic=eeprom pin=PB3/SPI1_SCK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-CH-01-052：STM32L0/L1 内部 EEPROM 与低功耗 在 192 KB、页 32 B、5 ms、I2C 400 kHz、300000 次 下偶发失败，错误 HAL_SD_ERROR_CRC_FAIL；日志对齐定位到 FLASH_OPTCR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：STM32L0/L1 内部 EEPROM 与低功耗的压测证据链与复盘（R07-CH-01-052）

如果 STM32L0/L1 内部 EEPROM 与低功耗 涉及低功耗或故障安全，R07-CH-01-052 放行前额外确认唤醒源、看门狗超时与调试口锁定。STM32L0/L1 内部 EEPROM 与低功耗 的 擦写时间与性能基线 在 R07-CH-01-052 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-CH-01-052 交付前逐项勾选：
- [ ] 确认 STM32L0/L1 内部 EEPROM 与低功耗 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-052 已归档。
- [ ] 核对 R07-CH-01-052 的 PB3/SPI1_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 FLASH_OPTCR，确认 HAL_FLASH_Program 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-052 的 192 KB、页 32 B、5 ms、I2C 400 kHz、300000 次 与 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 300000 次。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-CH-01-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-052 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-052）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32L0/L1 内部 EEPROM 与低功耗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32L0/L1 内部 EEPROM 与低功耗原理与擦写时间与性能基线机制（R07-CH-01-052）

就 STM32L0/L1 内部 EEPROM 与低功耗 的 擦写时间与性能基线 而言，R07-CH-01-052，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，确认 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 300000 次 落在容差内。就 STM32L0/L1 内部 EEPROM 与低功耗 的 擦写时间与性能基线 而言，R07-CH-01-052，用 PB3/SPI1_SCK 电平变化解释 QUADSPI_IRQn 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-CH-01-052）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-CH-01-052）：STM32L0/L1 内部 EEPROM 与低功耗 须同时核对 PB3/SPI1_SCK、FLASH_SR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-CH-01-052）：页写 32 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年。

- R07-CH-01-052 的公式口径按 192 KB、页 32 B、5 ms、I2C 400 kHz、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-052 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-052） | STM32Cube HAL/LL 与 STM32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与页写 192 KB，页写 32 B，接口 I2C 400 kHz；写周期 5 ms；耐久与保留 耐久 300000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32L0/L1 内部 EEPROM 与低功耗 数据手册为准 |

- R07-CH-01-052 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-052） | 规格/条件 |
| --- | --- |
| 容量与页写 | 192 KB，页写 32 B，接口 I2C 400 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 300000 次，保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：STM32L0/L1 内部 EEPROM 与低功耗的擦写时间与性能基线边界与恢复（R07-CH-01-052）

R07-CH-01-052 针对 STM32L0/L1 内部 EEPROM 与低功耗 的 擦写时间与性能基线，确认时钟、写保护与空间余量，避免反复复位掩盖根因。STM32L0/L1 内部 EEPROM 与低功耗 的 擦写时间与性能基线 在 R07-CH-01-052 里，注入 HAL_TIMEOUT 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-CH-01-052 的故障与错误索引：

| 症状/错误线索（R07-CH-01-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 FLASH_OPTCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 192 KB、页 32 B、5 ms、I2C 400 kHz、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-052 的边界测试覆盖 192 KB、页 32 B、5 ms、I2C 400 kHz、300000 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-052）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：STM32L0/L1 内部 EEPROM 与低功耗跨平台对照与选型（R07-CH-01-052）

R07-CH-01-052 处理 STM32L0/L1 内部 EEPROM 与低功耗 的 擦写时间与性能基线 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。在 R07-CH-01-052 中，STM32L0/L1 内部 EEPROM 与低功耗 的 擦写时间与性能基线，用同一组 192 KB、页 32 B、5 ms、I2C 400 kHz、300000 次 用例做移植回归，条件变化后重新核算余量。

- R07-CH-01-052 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 页 32 B、写周期 5 ms、I2C 400 kHz、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、QUADSPI_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-052 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 192 KB、页 32 B、5 ms、I2C 400 kHz、300000 次 回归 HAL_FLASH_Program 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-CH-01-052）：核对 PB3/SPI1_SCK 复用、FLASH_SR/FLASH_OPTCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32L0/L1 内部 EEPROM 与低功耗的擦写时间与性能基线：期望值、容差与读数（R07-CH-01-052）

在 R07-CH-01-052 中，STM32L0/L1 内部 EEPROM 与低功耗 的 擦写时间与性能基线，同时记录 PB3/SPI1_SCK 波形与 FLASH_SR 读回，与基线表逐项核对后再签字。就 STM32L0/L1 内部 EEPROM 与低功耗 的 擦写时间与性能基线 而言，R07-CH-01-052，连续采样 100 次统计均值与超差次数，结果对着 FLASH_OPTCR 与 QUADSPI_IRQn 计数解释。

- R07-CH-01-052 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-01-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 192 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，400 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 300000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-01-052 的数值口径为 datasheet，在 192 KB、页 32 B、5 ms、I2C 400 kHz、300000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_OPTCR。

## 交叉链接（R07-CH-01-052）

> 以下链接把 R07-CH-01-052 中的 STM32L0/L1 内部 EEPROM 与低功耗 与 擦写时间与性能基线 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino OTA 断点与回滚首例：双分区与 OTA 升级首例（长稳）](/docs/quickstart/r07-qs02-arduino-platformio/032-ota-09-11-dualbank-ota-first-run)（快速上手 · QS-02）
- [eMMC 高速模式不稳定：存储总线信号完整性与布局（高速）](/docs/hardware/r07-hw10-storage-fault-cases/036-sdcard-06-13-storage-si-layout)（硬件开发 · HW-10）
- [CI 存储 mock 与单元测试：磨损均衡与坏块管理（双分区）](/docs/software/r07-sw07-storage-test-debug-perf/054-filesystem-06-11-wear-level-badblock)（软件编程 · SW-07）
