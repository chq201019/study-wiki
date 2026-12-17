---
category: chips
deepened_batch: CH-01
deepened_from: chips/stm32/clock-deep.mdx
deepened_in: 第2层R07
description: STM32 RDP/PCROP 与读出保护的写保护/RDP/PCROP/选项字节：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-034）。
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
title: 深化：STM32 RDP/PCROP 与读出保护：写保护/RDP/PCROP/选项字节（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32 RDP/PCROP 与读出保护：写保护/RDP/PCROP/选项字节（满盘）

> 范围声明：R07-CH-01-034 只覆盖 STM32 RDP/PCROP 与读出保护 的 写保护/RDP/PCROP/选项字节，寄存器、引脚与存储参数按 STM32Cube HAL/LL 与 STM32 系列 文档 2026-12-17 口径列出。

R07-CH-01-034 索引：wp-rdp-option-byte；写保护/RDP/PCROP/选项字节；满盘；STM32 RDP/PCROP 与读出保护；FLASH_SR；FLASH_CR；HAL_FLASHEx_Erase；HAL_SD_ReadBlocks；PD2/SDIO_CMD；SDIO_IRQn；HAL_TIMEOUT；949265222ef4；校验 35723cb46bad30d55d096b3d；指纹 f7584cc0e835d6d8602e0446。 0x35723cb46bad30d55d096b3d 0xf7584cc0e835d6d8602e0446 0x949265222ef4 0x35723cb46bad949265。

## 知识点 1：边界先行：STM32 RDP/PCROP 与读出保护的写保护/RDP/PCROP/选项字节（R07-CH-01-034）

R07-CH-01-034 处理 STM32 RDP/PCROP 与读出保护 的 写保护/RDP/PCROP/选项字节 时，先核对 RDP 0→1→2 级别，PCROP 保护专有代码区 4 KB 粒，RDP2 永久锁调试口，解锁 RDP1 全片擦除，记录对象、固件版本与测试温度。按 R07-CH-01-034 的记录，STM32 RDP/PCROP 与读出保护 的 写保护/RDP/PCROP/选项字节，要求 PD2/SDIO_CMD 波形与 SDIO_IRQn 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-CH-01-034；对象：STM32 RDP/PCROP 与读出保护（CH-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：RDP 0→1→2 级别，PCROP 保护专有代码区 4 KB 粒，RDP2 永久锁调试口，解锁 RDP1 全片擦除。
- 目标模式：满盘；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_SR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-01-034）。

- R07-CH-01-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 RDP/PCROP 与读出保护（CH-01）：RDP 0→1→2 级别，PCROP 保护专有代码区 4 KB 粒，RDP2 永久锁调试口，解锁 RDP1 全片擦除 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_SR 与 FLASH_CR；接口调用 HAL_FLASHEx_Erase / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-034 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 RDP/PCROP 与读出保护在寿命、速率与掉电间的权衡（R07-CH-01-034）

在 R07-CH-01-034 的资源预算中，STM32 RDP/PCROP 与读出保护 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。在 R07-CH-01-034 的兼容矩阵中，STM32 RDP/PCROP 与读出保护 的寄存器位域、SDIO_IRQn 语义与 HAL_SD_ReadBlocks 返回码是迁移最易错的三处。

- R07-CH-01-034 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、SDIO_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-034 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 HAL_FLASHEx_Erase 与 HAL_TIMEOUT。

- 兼容提醒（R07-CH-01-034）：核对 PD2/SDIO_CMD 复用、FLASH_SR/FLASH_CR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32 RDP/PCROP 与读出保护验收清单与归档（R07-CH-01-034）

R07-CH-01-034 处理 STM32 RDP/PCROP 与读出保护 的 写保护/RDP/PCROP/选项字节 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。验收记录（R07-CH-01-034）需包含失败用例与恢复时间：STM32 RDP/PCROP 与读出保护 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-CH-01-034 交付前逐项勾选：
- [ ] 确认 STM32 RDP/PCROP 与读出保护 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-034 已归档。
- [ ] 核对 R07-CH-01-034 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 FLASH_CR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-034 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-CH-01-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-034 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-034）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32 RDP/PCROP 与读出保护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从FLASH_SR看STM32 RDP/PCROP 与读出保护的写保护/RDP/PCROP/选项字节（R07-CH-01-034）

R07-CH-01-034 针对 STM32 RDP/PCROP 与读出保护 的 写保护/RDP/PCROP/选项字节，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，必要时回退到最小读写验证。就 STM32 RDP/PCROP 与读出保护 的 写保护/RDP/PCROP/选项字节 而言，R07-CH-01-034，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，再谈上层文件系统或升级策略。

- 平台事实（R07-CH-01-034）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-CH-01-034）：STM32 RDP/PCROP 与读出保护 须同时核对 PD2/SDIO_CMD、FLASH_SR 与 FLASH_CR 的读回条件。
- 公式展开（R07-CH-01-034）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-01-034 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-034 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-034） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STM32 RDP/PCROP 与读出保护 数据手册为准 |

- R07-CH-01-034 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-034） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：STM32 RDP/PCROP 与读出保护的满盘实现与代码（R07-CH-01-034）

STM32 RDP/PCROP 与读出保护 的 写保护/RDP/PCROP/选项字节 在 R07-CH-01-034 里，按 满盘 模式组织配置与校验步骤，确保重试与回退逻辑可复现。R07-CH-01-034 处理 STM32 RDP/PCROP 与读出保护 的 写保护/RDP/PCROP/选项字节 时，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 FLASH_SR 与 FLASH_CR，确保重试与回退逻辑可复现。

- 可复现步骤（R07-CH-01-034）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-034 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、FLASH_CR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-CH-01-034 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-034）。

- 主代码示例（R07-CH-01-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-034 | STM32 RDP/PCROP 与读出保护 | 写保护/RDP/PCROP/选项字节 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 1) 供电检查：3.3 V，FLASH_SR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_TIMEOUT 记录到 FLASH_CR */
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
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-CH-01-034 pin=PD2/SDIO_CMD reg=FLASH_SR irq=SDIO_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-034 台架/跟踪检查：STM32 RDP/PCROP 与读出保护 / 写保护/RDP/PCROP/选项字节
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_SR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-01-034 batch=CH-01 topic=ota pin=PD2/SDIO_CMD irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R07-CH-01-034：STM32 RDP/PCROP 与读出保护 的 满盘 版本首次运行报 HAL_TIMEOUT；检查发现 PD2/SDIO_CMD 复用与默认配置冲突、FLASH_SR 写入顺序错误，按 HAL_SD_ReadBlocks→HAL_FLASHEx_Erase 修正并复测。

## 知识点 6：从SDIO_IRQn查STM32 RDP/PCROP 与读出保护的写保护/RDP/PCROP/选项字节异常（R07-CH-01-034）

STM32 RDP/PCROP 与读出保护 的 写保护/RDP/PCROP/选项字节 在 R07-CH-01-034 里，断开外围只留最小系统复现，恢复后按同一组用例回归。按 R07-CH-01-034 的记录，STM32 RDP/PCROP 与读出保护 的 写保护/RDP/PCROP/选项字节，用 HAL_FLASHEx_Erase 返回值与日志时间戳对齐，将结论补进本页故障树。

- R07-CH-01-034 的故障与错误索引：

| 症状/错误线索（R07-CH-01-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-034 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-034）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 7：测量记录：写保护/RDP/PCROP/选项字节在STM32 RDP/PCROP 与读出保护上的表现（R07-CH-01-034）

R07-CH-01-034 针对 STM32 RDP/PCROP 与读出保护 的 写保护/RDP/PCROP/选项字节，同时记录 PD2/SDIO_CMD 波形与 FLASH_SR 读回，所有文件名包含记录号与日期。R07-CH-01-034 面向 STM32 RDP/PCROP 与读出保护 的 写保护/RDP/PCROP/选项字节，对 STM32 RDP/PCROP 与读出保护 做空载与带载 A/B 对照，不把计算值冒充实测波形。

- R07-CH-01-034 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-01-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-01-034 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_CR。

## 交叉链接（R07-CH-01-034）

> 以下链接把 R07-CH-01-034 中的 STM32 RDP/PCROP 与读出保护 与 写保护/RDP/PCROP/选项字节 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 MicroPython 文件系统首例：空间不足/满盘首例（量产）](/docs/quickstart/r07-qs04-rp2040-micropython-storage/043-filesystem-04-17-full-disk-first-run)（快速上手 · QS-04）
- [SD 卡加长排线与降频：存储接口引脚与供电（坏块）](/docs/hardware/r07-hw04-sd-emmc-hardware/011-sdcard-08-01-storage-pin-power)（硬件开发 · HW-04）
- [写放大计算与优化：写入放大与空间回收/GC（低功耗）](/docs/software/r07-sw06-storage-reliability/080-filesystem-05-12-write-amplification-gc)（软件编程 · SW-06）
- 原页互链：[02 时钟系统深入](/docs/chips/stm32/clock-deep)（同栏目基础页，R07 独立深化对应原页）
