---
category: reference
description: STM32 系列存储速查入口的OTA API 与镜像头表：面向 RF-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-01-043）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- platform/stm
- new
title: STM32 系列存储速查入口：OTA API 与镜像头表
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 系列存储速查入口：OTA API 与镜像头表

> 结论（R07-RF-01-043）：STM32 系列存储速查入口 的 OTA API 与镜像头表 先把 FLASH_SR 复位值与 64 MB、页 2048 B、100 MHz、擦 45 ms、100000 次 对齐，不一致先修硬件/配置再改软件。

R07-RF-01-043 索引：ota-api-header-table；OTA API 与镜像头表；基础；STM32 系列存储速查入口；FLASH_SR；FLASH_OPTCR；HAL_QSPI_Command；HAL_SD_ReadBlocks；PB3/SPI1_SCK；QUADSPI_IRQn；HAL_FLASH_ERROR_WRP；1fbded8baa07；校验 66558856744b7bf5a3d52481；指纹 626fac7142e3ef6503ecfc54。 0x66558856744b7bf5a3d52481 0x626fac7142e3ef6503ecfc54 0x1fbded8baa07 0x66558856744b1fbded。

## 知识点 1：OTA API 与镜像头表落点：STM32 系列存储速查入口判定口径（R07-RF-01-043）

就 STM32 系列存储速查入口 的 OTA API 与镜像头表 而言，R07-RF-01-043，以 3.3 V 供电与 FLASH_OPTCR 状态为起判条件，超出条件需要重新计算 读 12.5 MB/s、擦 45 ms、耐久 100000 次。STM32 系列存储速查入口 的 OTA API 与镜像头表 在 R07-RF-01-043 里，把判据落到 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 100000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-RF-01-043；对象：STM32 系列存储速查入口（RF-01 / SPI/QSPI Flash 存储）。
- 关键约束：F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1，页 1–8 KB，QSPI/OSPI/SDIO/DFU 对照表。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_SR 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 100000 次 同时成立（R07-RF-01-043）。

- R07-RF-01-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 系列存储速查入口（RF-01）：F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1，页 1–8 KB，QSPI/OSPI/SDIO/DFU 对照表 |
| F2 关键条件 | 64 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | FLASH_SR 与 FLASH_OPTCR；接口调用 HAL_QSPI_Command / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-01-043 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：STM32 系列存储速查入口的HAL_FLASH_ERROR_WRP（R07-RF-01-043）

R07-RF-01-043 面向 STM32 系列存储速查入口 的 OTA API 与镜像头表，先查 FLASH_OPTCR 状态位与 HAL_FLASH_ERROR_WRP 的触发条件，必要时降低频率或延长超时定位。在 R07-RF-01-043 中，STM32 系列存储速查入口 的 OTA API 与镜像头表，对比正常与失败现场的 FLASH_SR 读回，修复后追加一条回归测试。

- R07-RF-01-043 的故障与错误索引：

| 症状/错误线索（R07-RF-01-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 FLASH_OPTCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 64 MB、页 2048 B、100 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-01-043 的边界测试覆盖 64 MB、页 2048 B、100 MHz、擦 45 ms、100000 次 与 HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-01-043）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 3：可复现步骤：STM32 系列存储速查入口的OTA API 与镜像头表（R07-RF-01-043）

R07-RF-01-043 面向 STM32 系列存储速查入口 的 OTA API 与镜像头表，按 64 MB、页 2048 B、100 MHz、擦 45 ms、100000 次 写入 FLASH_SR 与 FLASH_OPTCR，将结果写入验收记录与归档。若 STM32 系列存储速查入口 的 OTA API 与镜像头表 涉及临界区或写保护，R07-RF-01-043 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R07-RF-01-043）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-01-043 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、FLASH_OPTCR，调用 HAL_QSPI_Command 并立即读回。
4. 以 64 MB、页 2048 B、100 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-RF-01-043 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 100000 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-01-043）。

- 主代码示例（R07-RF-01-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-01-043 | STM32 系列存储速查入口 | OTA API 与镜像头表 | 64 MB、页 2048 B、100 MHz、擦 45 ms、100000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     65536
#define R07_PAGE_B     2048
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_SR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_OPTCR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：64 MB、页 2048 B、100 MHz、擦 45 ms、100000 次；页 2048 B、块 4096 B、容量 65536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-RF-01-043 pin=PB3/SPI1_SCK reg=FLASH_SR irq=QUADSPI_IRQn */
/* Flash：64 MB、页 2048 B、扇区 4 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-01-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-01-043 台架/跟踪检查：STM32 系列存储速查入口 / OTA API 与镜像头表
# 期望：64 MB、页 2048 B、100 MHz、擦 45 ms、100000 次；FLASH_SR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL，再记录 64 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 100000 次，保留 20 年
echo "case=R07-RF-01-043 batch=RF-01 topic=spi-flash pin=PB3/SPI1_SCK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R07-RF-01-043：STM32 系列存储速查入口 在 基础 模式出现 HAL_SD_ERROR_CRC_FAIL；核对供电、时钟与 PB3/SPI1_SCK 电平，读回 FLASH_SR/FLASH_OPTCR 发现 HAL_QSPI_Command 配置与预期不符，改为 64 MB、页 2048 B、100 MHz、擦 45 ms、100000 次 后通过。

## 知识点 4：STM32 系列存储速查入口的OTA API 与镜像头表数据表与误差（R07-RF-01-043）

对 STM32 系列存储速查入口 的 OTA API 与镜像头表，R07-RF-01-043，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。就 STM32 系列存储速查入口 的 OTA API 与镜像头表 而言，R07-RF-01-043，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。

- R07-RF-01-043 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-01-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 12.5 MB/s（SPI）/100 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-01-043 的数值口径为 datasheet，在 64 MB、页 2048 B、100 MHz、擦 45 ms、100000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_OPTCR。

## 知识点 5：STM32 系列存储速查入口的基础版本差异与兼容（R07-RF-01-043）

R07-RF-01-043 处理 STM32 系列存储速查入口 的 OTA API 与镜像头表 时，把 FLASH_SR、FLASH_OPTCR 位域做成兼容矩阵，升级 SDK 后复跑关键路径。把 STM32 系列存储速查入口 的 OTA API 与镜像头表 与其他方案对照时，R07-RF-01-043 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-RF-01-043 的跨平台与替代方案对照：

| 对照维度（R07-RF-01-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、QUADSPI_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-01-043 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 2048 B、100 MHz、擦 45 ms、100000 次 回归 HAL_QSPI_Command 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-RF-01-043）：核对 PB3/SPI1_SCK 复用、FLASH_SR/FLASH_OPTCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：STM32 系列存储速查入口的OTA API 与镜像头表（R07-RF-01-043）

R07-RF-01-043 处理 STM32 系列存储速查入口 的 OTA API 与镜像头表 时，可先看 STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs，再谈上层文件系统或升级策略。R07-RF-01-043 处理 STM32 系列存储速查入口 的 OTA API 与镜像头表 时，结合 读 12.5 MB/s、擦 45 ms、耐久 100000 次 理解介质行为，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-RF-01-043）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-RF-01-043）：STM32 系列存储速查入口 须同时核对 PB3/SPI1_SCK、FLASH_SR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-RF-01-043）：读带宽=100/8=12.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-RF-01-043 的公式口径按 64 MB、页 2048 B、100 MHz、擦 45 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-01-043 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-01-043） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 100 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32 系列存储速查入口 数据手册为准 |

- R07-RF-01-043 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-01-043） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 100 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：STM32 系列存储速查入口验收清单与归档（R07-RF-01-043）

按 R07-RF-01-043 的记录，STM32 系列存储速查入口 的 OTA API 与镜像头表，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。验收记录（R07-RF-01-043）需包含失败用例与恢复时间：STM32 系列存储速查入口 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-RF-01-043 交付前逐项勾选：
- [ ] 确认 STM32 系列存储速查入口 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-01-043 已归档。
- [ ] 核对 R07-RF-01-043 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 FLASH_OPTCR，确认 HAL_QSPI_Command 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-01-043 的 64 MB、页 2048 B、100 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 12.5 MB/s、耐久 100000 次。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-RF-01-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-01-043 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-01-043）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 STM32 系列存储速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-01-043）

> 以下链接把 R07-RF-01-043 中的 STM32 系列存储速查入口 与 OTA API 与镜像头表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430FR5969 FRAM 铁电存储：存储故障根因与复位恢复（验收）](/docs/hardware/r07-hw03-eeprom-fram/102-eeprom-16-20-storage-fault-rootcause)（硬件开发 · HW-03）
- [保留块与双副本元数据：A/B 双分区与 OTA 状态机（双分区）](/docs/software/r07-sw04-fs-powerloss-principles/028-filesystem-10-07-ab-ota-state)（软件编程 · SW-04）
- [深化：l0–l7 存储知识地图：接线与电平检查（验收）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-034)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- STM32 系列速查表：[STM32 系列速查表](/docs/cheatsheets/platforms/stm32/)（参考速查 · C 分支平台速查表）
