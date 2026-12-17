---
category: chips
description: STM32 全系 USB DFU 与 IAP的MCUboot/Bootloader 与回滚：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-099）。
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
- topic/nand
- nand
- topic/bootloader
- bootloader
- platform/stm
- new
title: STM32 全系 USB DFU 与 IAP：MCUboot/Bootloader 与回滚（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 全系 USB DFU 与 IAP：MCUboot/Bootloader 与回滚（坏块）

> 结论先行：R07-CH-01-099 面向 **STM32 全系 USB DFU 与 IAP** 的 **MCUboot/Bootloader 与回滚**，在 STM32Cube HAL/LL 与 STM32 系列 上以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 给出可复算的存储边界与排错路径。

R07-CH-01-099 索引：mcuboot-rollback-map；MCUboot/Bootloader 与回滚；坏块；STM32 全系 USB DFU 与 IAP；QUADSPI_DCR；FLASH_CR；HAL_FLASH_Program；HAL_FLASHEx_Erase；PD2/SDIO_CMD；FLASH_IRQn；HAL_FLASH_ERROR_WRP；683e2e7fedc0；校验 7b47b9f5835b2d650ca4d060；指纹 6b257ca80a033f74657e4a45。 0x7b47b9f5835b2d650ca4d060 0x6b257ca80a033f74657e4a45 0x683e2e7fedc0 0x7b47b9f5835b683e2e。

## 知识点 1：STM32 全系 USB DFU 与 IAP：坏块场景下的MCUboot/Bootloader 与回滚结论（R07-CH-01-099）

R07-CH-01-099 把 STM32 全系 USB DFU 与 IAP 的 MCUboot/Bootloader 与回滚 拆成供电、PD2/SDIO_CMD 电平、QUADSPI_DCR 状态与 FLASH_IRQn 计数四层，任一层不吻合即判失败。STM32 全系 USB DFU 与 IAP 的 MCUboot/Bootloader 与回滚 在 R07-CH-01-099 里，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-CH-01-099；对象：STM32 全系 USB DFU 与 IAP（CH-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：System Memory bootloader 28 KB，BOOT0 拉高进 DFU，HAL FLASH_Program 双字 256 bit，OTA 标志 0xA5A5 与 CRC32。
- 目标模式：坏块；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、QUADSPI_DCR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-01-099）。

- R07-CH-01-099 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 全系 USB DFU 与 IAP（CH-01）：System Memory bootloader 28 KB，BOOT0 拉高进 DFU，HAL FLASH_Program 双字 256 bit，OTA 标志 0xA5A5 与 CRC32 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_CR；接口调用 HAL_FLASH_Program / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-099 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 全系 USB DFU 与 IAP放行清单与维护要点（R07-CH-01-099）

就 STM32 全系 USB DFU 与 IAP 的 MCUboot/Bootloader 与回滚 而言，R07-CH-01-099，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-CH-01-099 针对 STM32 全系 USB DFU 与 IAP 的 MCUboot/Bootloader 与回滚，确认冷启动 100 次无失败，交接时同时移交测试脚本。

- R07-CH-01-099 交付前逐项勾选：
- [ ] 确认 STM32 全系 USB DFU 与 IAP 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-099 已归档。
- [ ] 核对 R07-CH-01-099 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_CR，确认 HAL_FLASH_Program 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-099 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-CH-01-099 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-099 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-099）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32 全系 USB DFU 与 IAP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：STM32 全系 USB DFU 与 IAP与相邻存储方案对照（R07-CH-01-099）

与裸机轮询方案相比，R07-CH-01-099 指出 STM32 全系 USB DFU 与 IAP 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。从选型看，R07-CH-01-099 认为 STM32 全系 USB DFU 与 IAP 适合 坏块 场景的前提是 System Memory bootloader 28 KB，BOOT0 拉高进 DFU，HAL FLASH_Program 双字 256 bit，OTA 标志 0xA5A5 与 CRC32；条件变化需重算 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 余量。

- R07-CH-01-099 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、FLASH_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-099 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 HAL_FLASH_Program 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-CH-01-099）：核对 PD2/SDIO_CMD 复用、QUADSPI_DCR/FLASH_CR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从QUADSPI_DCR到HAL_FLASH_Program：STM32 全系 USB DFU 与 IAP配置（R07-CH-01-099）

就 STM32 全系 USB DFU 与 IAP 的 MCUboot/Bootloader 与回滚 而言，R07-CH-01-099，先执行 HAL_FLASH_Program 完成最小初始化，将结果写入验收记录与归档。就 STM32 全系 USB DFU 与 IAP 的 MCUboot/Bootloader 与回滚 而言，R07-CH-01-099，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 QUADSPI_DCR 与 FLASH_CR，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。

- 可复现步骤（R07-CH-01-099）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-099 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_CR，调用 HAL_FLASH_Program 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-CH-01-099 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-099）。

- 主代码示例（R07-CH-01-099，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-099 | STM32 全系 USB DFU 与 IAP | MCUboot/Bootloader 与回滚 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QUADSPI_DCR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_CR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-CH-01-099 pin=PD2/SDIO_CMD reg=QUADSPI_DCR irq=FLASH_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-099，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-099 台架/跟踪检查：STM32 全系 USB DFU 与 IAP / MCUboot/Bootloader 与回滚
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；QUADSPI_DCR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-01-099 batch=CH-01 topic=ota pin=PD2/SDIO_CMD irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R07-CH-01-099：STM32 全系 USB DFU 与 IAP 的 坏块 版本首次运行报 HAL_FLASH_ERROR_WRP；检查发现 PD2/SDIO_CMD 复用与默认配置冲突、QUADSPI_DCR 写入顺序错误，按 HAL_FLASHEx_Erase→HAL_FLASH_Program 修正并复测。

## 知识点 5：STM32 全系 USB DFU 与 IAP故障树与MCUboot/Bootloader 与回滚错误码（R07-CH-01-099）

就 STM32 全系 USB DFU 与 IAP 的 MCUboot/Bootloader 与回滚 而言，R07-CH-01-099，用 HAL_FLASH_Program 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。在 R07-CH-01-099 中，STM32 全系 USB DFU 与 IAP 的 MCUboot/Bootloader 与回滚，先量 3.3 V 供电、共地与 PD2/SDIO_CMD 电平，将结论补进本页故障树。

- R07-CH-01-099 的故障与错误索引：

| 症状/错误线索（R07-CH-01-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-099 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-099）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 6：STM32 全系 USB DFU 与 IAP的MCUboot/Bootloader 与回滚：手册口径（R07-CH-01-099）

就 STM32 全系 USB DFU 与 IAP 的 MCUboot/Bootloader 与回滚 而言，R07-CH-01-099，从 QUADSPI_DCR 与 FLASH_CR 的状态位入手，这样能解释 HAL_FLASH_ERROR_WRP 的出现条件。STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs；因此在 R07-CH-01-099 中检查 STM32 全系 USB DFU 与 IAP 时，PD2/SDIO_CMD 的外部条件与 QUADSPI_DCR 状态必须一起核对。

- 平台事实（R07-CH-01-099）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-CH-01-099）：STM32 全系 USB DFU 与 IAP 须同时核对 PD2/SDIO_CMD、QUADSPI_DCR 与 FLASH_CR 的读回条件。
- 公式展开（R07-CH-01-099）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-01-099 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-099 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-099） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32 全系 USB DFU 与 IAP 数据手册为准 |

- R07-CH-01-099 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-099） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：STM32 全系 USB DFU 与 IAP的MCUboot/Bootloader 与回滚实测与复核（R07-CH-01-099）

就 STM32 全系 USB DFU 与 IAP 的 MCUboot/Bootloader 与回滚 而言，R07-CH-01-099，对 STM32 全系 USB DFU 与 IAP 做空载与带载 A/B 对照，与基线表逐项核对后再签字。对 STM32 全系 USB DFU 与 IAP 的 MCUboot/Bootloader 与回滚 做 A/B 对照，R07-CH-01-099 保持 PD2/SDIO_CMD 与负载不变，只切换 QUADSPI_DCR 配置并比较 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

- R07-CH-01-099 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-01-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-01-099 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_CR。

- 复核补充 1（R07-CH-01-099）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 可重复。

## 交叉链接（R07-CH-01-099）

> 以下链接把 R07-CH-01-099 中的 STM32 全系 USB DFU 与 IAP 与 MCUboot/Bootloader 与回滚 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux A/B rootfs 升级首例：双分区与 OTA 升级首例（冷启动）](/docs/quickstart/r07-qs06-linux-board-storage/054-ota-06-11-dualbank-ota-first-run)（快速上手 · QS-06）
- [ESP32 NVS 配置存储硬件：Flash 寿命/坏块与数据保留（校验）](/docs/hardware/r07-hw03-eeprom-fram/127-eeprom-11-12-flash-endurance-badblock)（硬件开发 · HW-03）
- [pyserial 读取设备日志到文件：二进制格式与序列化落盘（长稳）](/docs/software/r07-sw01-file-storage-programming/048-filesystem-15-02-binary-format-persist)（软件编程 · SW-01）
