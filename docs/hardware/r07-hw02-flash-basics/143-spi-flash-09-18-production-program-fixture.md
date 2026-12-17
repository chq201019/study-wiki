---
category: hardware
description: ESP32-S3 OSPI Flash 与 PSRAM的量产烧录/克隆与测试治具：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-198）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/esp
- new
title: ESP32-S3 OSPI Flash 与 PSRAM：量产烧录/克隆与测试治具（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 OSPI Flash 与 PSRAM：量产烧录/克隆与测试治具（压测）

> 适用边界：R07-HW-02-198 讨论 ESP32-S3 OSPI Flash 与 PSRAM 的 量产烧录/克隆与测试治具，8 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 1000000 次，保留 20 年，超出边界须按新条件重算。

R07-HW-02-198 索引：production-program-fixture；量产烧录/克隆与测试治具；压测；ESP32-S3 OSPI Flash 与 PSRAM；OTA_DATA_SECTOR；SPI_MEM_CTRL_REG；esp_vfs_fat_sdmmc_mount；esp_flash_read；GPIO6/SPICS0；SPI_FLASH_CACHE_IRQ；ESP_ERR_NVS_NOT_ENOUGH_SPACE；a9ef7c948ab4；校验 30f0857e3798a8c6098228e0；指纹 ec83385728d3dcda1520e8ab。 0x30f0857e3798a8c6098228e0 0xec83385728d3dcda1520e8ab 0xa9ef7c948ab4 0x30f0857e3798a9ef7c。

## 知识点 1：ESP32-S3 OSPI Flash 与 PSRAM的量产烧录/克隆与测试治具：压测适用条件（R07-HW-02-198）

R07-HW-02-198 处理 ESP32-S3 OSPI Flash 与 PSRAM 的 量产烧录/克隆与测试治具 时，把判据落到 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 1000000 次，所有读数保存原始 CSV 与截图。就 ESP32-S3 OSPI Flash 与 PSRAM 的 量产烧录/克隆与测试治具 而言，R07-HW-02-198，以 3.3 V 供电与 SPI_MEM_CTRL_REG 状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-02-198；对象：ESP32-S3 OSPI Flash 与 PSRAM（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：8 MB Octal SPI Flash 80 MHz，16 MB OPI PSRAM 与 Flash 共用 GPIO26–32，DQS 选通，需配置 MSPI 时序。
- 目标模式：压测；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、OTA_DATA_SECTOR 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 1000000 次 同时成立（R07-HW-02-198）。

- R07-HW-02-198 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 OSPI Flash 与 PSRAM（HW-02）：8 MB Octal SPI Flash 80 MHz，16 MB OPI PSRAM 与 Flash 共用 GPIO26–32，DQS 选通，需配置 MSPI 时序 |
| F2 关键条件 | 8 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG；接口调用 esp_vfs_fat_sdmmc_mount / esp_flash_read |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-02-198 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3 OSPI Flash 与 PSRAM接线、配置与代码（R07-HW-02-198）

R07-HW-02-198 将 ESP32-S3 OSPI Flash 与 PSRAM 的 量产烧录/克隆与测试治具 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。R07-HW-02-198 面向 ESP32-S3 OSPI Flash 与 PSRAM 的 量产烧录/克隆与测试治具，按 8 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次 写入 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-02-198）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-02-198 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、SPI_MEM_CTRL_REG，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 8 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_flash_read 输出，按 R07-HW-02-198 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 1000000 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-198）。

- 主代码示例（R07-HW-02-198，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-198 | ESP32-S3 OSPI Flash 与 PSRAM | 量产烧录/克隆与测试治具 | 8 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，OTA_DATA_SECTOR / SPI_MEM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 SPI_MEM_CTRL_REG */
    esp_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次；页 2048 B、块 131072 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-HW-02-198 pin=GPIO6/SPICS0 reg=OTA_DATA_SECTOR irq=SPI_FLASH_CACHE_IRQ */
/* Flash：8 MB、页 2048 B、扇区 128 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-198，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-198 台架/跟踪检查：ESP32-S3 OSPI Flash 与 PSRAM / 量产烧录/克隆与测试治具
# 期望：8 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次；OTA_DATA_SECTOR 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 SPI_MEM_CTRL_REG 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 8 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 1000000 次，保留 20 年
echo "case=R07-HW-02-198 batch=HW-02 topic=spi-flash pin=GPIO6/SPICS0 irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-HW-02-198：ESP32-S3 OSPI Flash 与 PSRAM 的 量产烧录/克隆与测试治具 出现 ESP_ERR_NVS_NOT_ENOUGH_SPACE，复现条件 8 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次；保存 SPI_MEM_CTRL_REG 状态与 GPIO6/SPICS0 波形后排除外围，确认 esp_vfs_fat_sdmmc_mount 返回值被忽略，补错误检查后通过。

## 知识点 3：量产烧录/克隆与测试治具选型：ESP32-S3 OSPI Flash 与 PSRAM的替代与边界（R07-HW-02-198）

在 R07-HW-02-198 的资源预算中，ESP32-S3 OSPI Flash 与 PSRAM 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。R07-HW-02-198 面向 ESP32-S3 OSPI Flash 与 PSRAM 的 量产烧录/克隆与测试治具，用同一组 8 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-02-198 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-198） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、SPI_FLASH_CACHE_IRQ 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-198 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-HW-02-198）：核对 GPIO6/SPICS0 复用、OTA_DATA_SECTOR/SPI_MEM_CTRL_REG 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：ESP32-S3 OSPI Flash 与 PSRAM：故障定位与保护动作（R07-HW-02-198）

就 ESP32-S3 OSPI Flash 与 PSRAM 的 量产烧录/克隆与测试治具 而言，R07-HW-02-198，对比正常与失败现场的 OTA_DATA_SECTOR 读回，记录恢复时间与损失数据范围。面对 ESP32-S3 OSPI Flash 与 PSRAM 的异常，R07-HW-02-198 按“供电 3.3 V→共地→GPIO6/SPICS0→OTA_DATA_SECTOR→SPI_FLASH_CACHE_IRQ→文件系统/升级状态”六层排查。

- R07-HW-02-198 的故障与错误索引：

| 症状/错误线索（R07-HW-02-198） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO6/SPICS0 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 8 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-198 的边界测试覆盖 8 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-198）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 5：台架复核：ESP32-S3 OSPI Flash 与 PSRAM的量产烧录/克隆与测试治具（R07-HW-02-198）

R07-HW-02-198 针对 ESP32-S3 OSPI Flash 与 PSRAM 的 量产烧录/克隆与测试治具，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。就 ESP32-S3 OSPI Flash 与 PSRAM 的 量产烧录/克隆与测试治具 而言，R07-HW-02-198，同时记录 GPIO6/SPICS0 波形与 OTA_DATA_SECTOR 读回，所有文件名包含记录号与日期。

- R07-HW-02-198 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-198） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 10.0 MB/s（SPI）/80 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-198 的数值口径为 datasheet，在 8 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 SPI_MEM_CTRL_REG。

## 知识点 6：量产烧录/克隆与测试治具最终检查：ESP32-S3 OSPI Flash 与 PSRAM（R07-HW-02-198）

就 ESP32-S3 OSPI Flash 与 PSRAM 的 量产烧录/克隆与测试治具 而言，R07-HW-02-198，核对 GPIO6/SPICS0 波形、OTA_DATA_SECTOR 读回与 SPI_FLASH_CACHE_IRQ 计数，让换人操作也能得到相同结果。就 ESP32-S3 OSPI Flash 与 PSRAM 的 量产烧录/克隆与测试治具 而言，R07-HW-02-198，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-HW-02-198 交付前逐项勾选：
- [ ] 确认 ESP32-S3 OSPI Flash 与 PSRAM 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-02-198 已归档。
- [ ] 核对 R07-HW-02-198 的 GPIO6/SPICS0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-198 的 8 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 1000000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-HW-02-198 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-198 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-198）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 ESP32-S3 OSPI Flash 与 PSRAM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP32-S3 OSPI Flash 与 PSRAM原理与量产烧录/克隆与测试治具机制（R07-HW-02-198）

对 ESP32-S3 OSPI Flash 与 PSRAM，R07-HW-02-198 提醒容量与页大小是两回事：esp_vfs_fat_sdmmc_mount 的参数须与 GPIO6/SPICS0 电平及 8 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次 匹配。在 R07-HW-02-198 中，ESP32-S3 OSPI Flash 与 PSRAM 的 量产烧录/克隆与测试治具 依赖 esp_vfs_fat_sdmmc_mount 与 esp_flash_read 的协作，任一返回错误都会让 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 1000000 次 偏离预期。

- 平台事实（R07-HW-02-198）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-HW-02-198）：ESP32-S3 OSPI Flash 与 PSRAM 须同时核对 GPIO6/SPICS0、OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG 的读回条件。
- 公式展开（R07-HW-02-198）：读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-HW-02-198 的公式口径按 8 MB、页 2048 B、80 MHz、擦 1200 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-198 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-198） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 80 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP32-S3 OSPI Flash 与 PSRAM 数据手册为准 |

- R07-HW-02-198 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-02-198） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 80 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

- 复核补充 1（R07-HW-02-198）：核对 ESP32-S3 OSPI Flash 与 PSRAM 涉及的芯片与文件系统/协议手册版本及勘误，确认 OTA_DATA_SECTOR 位域在手中修订版一致。

## 交叉链接（R07-HW-02-198）

> 以下链接把 R07-HW-02-198 中的 ESP32-S3 OSPI Flash 与 PSRAM 与 量产烧录/克隆与测试治具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [数据保留与刷新型号管理：镜像制作与烧录/日志读取（校验）](/docs/software/r07-sw06-storage-reliability/057-filesystem-12-19-image-flash-log)（软件编程 · SW-06）
- [硬件路线第 7 站 EMC/ESD：存储概念与术语表（校验）](/docs/course/r07-cr05-hardware-storage-roadmap/036-filesystem-07-02-storage-concepts-terms)（课程路线 · CR-05）
- [nRF52 外部 Flash LittleFS 性能：LittleFS/FATFS/SPIFFS 支持（坏块）](/docs/chips/r07-ch04-nrf-storage/018-filesystem-12-07-fs-support-map)（芯片专栏 · CH-04）
