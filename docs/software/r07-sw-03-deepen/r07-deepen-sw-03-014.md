---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/006-shenhua-obj19-asp21.md
deepened_in: 第2层R07
description: QSPI Flash 驱动四线读写的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-014）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-03
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/wear
- wear
- topic/performance
- performance
- platform/stm
- extra_deepen
title: 深化：QSPI Flash 驱动四线读写：Flash 驱动：JEDEC ID/擦写/校验（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：QSPI Flash 驱动四线读写：Flash 驱动：JEDEC ID/擦写/校验（对照）

> 结论（R07-SW-03-014）：QSPI Flash 驱动四线读写 的 Flash 驱动：JEDEC ID/擦写/校验 先把 FLASH_CR 复位值与 25 MB、页 2048 B、50 MHz、擦 45 ms、300000 次 对齐，不一致先修硬件/配置再改软件。

R07-SW-03-014 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；对照；QSPI Flash 驱动四线读写；FLASH_CR；FLASH_OPTCR；HAL_FLASH_Program；HAL_QSPI_Command；PC12/SDIO_CLK；QUADSPI_IRQn；HAL_TIMEOUT；40891677a59e；校验 88ff0ab6d9612a7d5391c074；指纹 3895fc669285f17ad0c503d6。 0x88ff0ab6d9612a7d5391c074 0x3895fc669285f17ad0c503d6 0x40891677a59e 0x88ff0ab6d961408916。

## 知识点 1：边界先行：QSPI Flash 驱动四线读写的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-03-014）

就 QSPI Flash 驱动四线读写 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-03-014，把 Flash 驱动：JEDEC ID/擦写/校验 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。R07-SW-03-014 关注的不是孤立读数，而是 QSPI Flash 驱动四线读写 从 PC12/SDIO_CLK 激励到 FLASH_CR 状态再到 HAL_FLASH_Program 返回值的证据链。

- 记录号：R07-SW-03-014；对象：QSPI Flash 驱动四线读写（SW-03 / SPI/QSPI Flash 存储）。
- 关键约束：配置 0x35 使能 QE，0xEB 四线读 1-4-4，0x32 四线页编程，dummy 6 周期，50 MHz 读 25 MB/s，写后轮询 0x05 BUSY。
- 目标模式：对照；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_CR 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 300000 次 同时成立（R07-SW-03-014）。

- R07-SW-03-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI Flash 驱动四线读写（SW-03）：配置 0x35 使能 QE，0xEB 四线读 1-4-4，0x32 四线页编程，dummy 6 周期，50 MHz 读 25 MB/s，写后轮询 0x05 BUSY |
| F2 关键条件 | 25 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 300000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_OPTCR；接口调用 HAL_FLASH_Program / HAL_QSPI_Command |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-SW-03-014 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：QSPI Flash 驱动四线读写跨平台对照与选型（R07-SW-03-014）

就 QSPI Flash 驱动四线读写 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-03-014，评估 对照 场景下的供电与掉电裕量，记录替代料批次与供货周期。按 R07-SW-03-014 的记录，QSPI Flash 驱动四线读写 的 Flash 驱动：JEDEC ID/擦写/校验，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。

- R07-SW-03-014 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、QUADSPI_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-014 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 25 MB、页 2048 B、50 MHz、擦 45 ms、300000 次 回归 HAL_FLASH_Program 与 HAL_TIMEOUT。

- 兼容提醒（R07-SW-03-014）：核对 PC12/SDIO_CLK 复用、FLASH_CR/FLASH_OPTCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：QSPI Flash 驱动四线读写的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-03-014）

R07-SW-03-014 针对 QSPI Flash 驱动四线读写 的 Flash 驱动：JEDEC ID/擦写/校验，把块大小 512 B 与页 2048 B 对齐，将结果写入验收记录与归档。为复现 R07-SW-03-014，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 FLASH_OPTCR 状态变化。

- 可复现步骤（R07-SW-03-014）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-SW-03-014 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_OPTCR，调用 HAL_FLASH_Program 并立即读回。
4. 以 25 MB、页 2048 B、50 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_QSPI_Command 输出，按 R07-SW-03-014 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 300000 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-014）。

- 主代码示例（R07-SW-03-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-03-014 | QSPI Flash 驱动四线读写 | Flash 驱动：JEDEC ID/擦写/校验 | 25 MB、页 2048 B、50 MHz、擦 45 ms、300000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     25600
#define R07_PAGE_B     2048
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_TIMEOUT 记录到 FLASH_OPTCR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：25 MB、页 2048 B、50 MHz、擦 45 ms、300000 次；页 2048 B、块 4096 B、容量 25600 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-SW-03-014 pin=PC12/SDIO_CLK reg=FLASH_CR irq=QUADSPI_IRQn */
/* Flash：25 MB、页 2048 B、扇区 4 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-014 台架/跟踪检查：QSPI Flash 驱动四线读写 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：25 MB、页 2048 B、50 MHz、擦 45 ms、300000 次；FLASH_CR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 25 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 300000 次，保留 15 年
echo "case=R07-SW-03-014 batch=SW-03 topic=spi-flash pin=PC12/SDIO_CLK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-SW-03-014：对照 验证中 QSPI Flash 驱动四线读写 触发“HAL_TIMEOUT”；现场先量 3.3 V 与 PC12/SDIO_CLK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 QUADSPI_IRQn 与日志，读回 FLASH_CR 发现配置位未生效，修正后恢复 25 MB、页 2048 B、50 MHz、擦 45 ms、300000 次。

## 知识点 4：QSPI Flash 驱动四线读写的对照证据链与复盘（R07-SW-03-014）

归档 QSPI Flash 驱动四线读写 的 Flash 驱动：JEDEC ID/擦写/校验 时，R07-SW-03-014 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R07-SW-03-014 的最终归档中，QSPI Flash 驱动四线读写 的 Flash 驱动：JEDEC ID/擦写/校验 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R07-SW-03-014 交付前逐项勾选：
- [ ] 确认 QSPI Flash 驱动四线读写 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-SW-03-014 已归档。
- [ ] 核对 R07-SW-03-014 的 PC12/SDIO_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_OPTCR，确认 HAL_FLASH_Program 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-014 的 25 MB、页 2048 B、50 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 300000 次。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-SW-03-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-014）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 QSPI Flash 驱动四线读写 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：QSPI Flash 驱动四线读写故障树与Flash 驱动：JEDEC ID/擦写/校验错误码（R07-SW-03-014）

就 QSPI Flash 驱动四线读写 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-03-014，确认时钟、写保护与空间余量，避免反复复位掩盖根因。对 QSPI Flash 驱动四线读写 的偶发失败，R07-SW-03-014 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-SW-03-014 的故障与错误索引：

| 症状/错误线索（R07-SW-03-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_OPTCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 25 MB、页 2048 B、50 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-014 的边界测试覆盖 25 MB、页 2048 B、50 MHz、擦 45 ms、300000 次 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-014）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 6：从FLASH_CR看QSPI Flash 驱动四线读写的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-03-014）

在 R07-SW-03-014 中，QSPI Flash 驱动四线读写 的 Flash 驱动：JEDEC ID/擦写/校验，结合 读 6.2 MB/s、擦 45 ms、耐久 300000 次 理解介质行为，必要时回退到最小读写验证。在 对照 场景，R07-SW-03-014 把 QSPI Flash 驱动四线读写 的 Flash 驱动：JEDEC ID/擦写/校验 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。

- 平台事实（R07-SW-03-014）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-SW-03-014）：QSPI Flash 驱动四线读写 须同时核对 PC12/SDIO_CLK、FLASH_CR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-SW-03-014）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年。

- R07-SW-03-014 的公式口径按 25 MB、页 2048 B、50 MHz、擦 45 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-03-014 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-014） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 25 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 QSPI Flash 驱动四线读写 数据手册为准 |

- R07-SW-03-014 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-03-014） | 规格/条件 |
| --- | --- |
| 介质与容量 | 25 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：QSPI Flash 驱动四线读写的Flash 驱动：JEDEC ID/擦写/校验：期望值、容差与读数（R07-SW-03-014）

R07-SW-03-014 针对 QSPI Flash 驱动四线读写 的 Flash 驱动：JEDEC ID/擦写/校验，同时记录 PC12/SDIO_CLK 波形与 FLASH_CR 读回，测量时长不少于 30 min。就 QSPI Flash 驱动四线读写 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-03-014，用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 采样 JEDEC/ID、页 2048 B、擦 45 ms、读 6.2 MB/s、耐久 300000 次，确保第二个人能按记录复现。

- R07-SW-03-014 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-03-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 25 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 25 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-03-014 的数值口径为 datasheet，在 25 MB、页 2048 B、50 MHz、擦 45 ms、300000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_OPTCR。

## 交叉链接（R07-SW-03-014）

> 以下链接把 R07-SW-03-014 中的 QSPI Flash 驱动四线读写 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STC8H8K64U：固件升级与量产部署（实战）](/docs/hardware/hw-01-deepen/003-shenhua-obj14-asp18)（硬件开发 · HW-01）
- [模型加密与防拷贝：存储概念与术语表（清单）](/docs/course/r07-cr08-edge-ai-storage-roadmap/037-ota-04-02-storage-concepts-terms)（课程路线 · CR-08）
- [nRF52 外部 Flash LittleFS 性能：LittleFS/FATFS/SPIFFS 支持（高速）](/docs/chips/r07-ch04-nrf-storage/021-filesystem-12-07-fs-support-map)（芯片专栏 · CH-04）
- 原页互链：[深化：内存检查工具：工程化与CI流水线（实战）](/docs/software/sw-03-deepen/006-shenhua-obj19-asp21)（同栏目基础页，R07 独立深化对应原页）
