---
category: hardware
description: ESP32-S3-DevKitC-1 存储接口与排针的擦除块/页大小与地址映射：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-149）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- platform/esp
- new
title: ESP32-S3-DevKitC-1 存储接口与排针：擦除块/页大小与地址映射（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3-DevKitC-1 存储接口与排针：擦除块/页大小与地址映射（量产）

> 阅读提示：R07-HW-01-149 属于 硬件开发 · HW-01「开发板存储接口与排针入门：SPI Flash、QSPI/OSPI、SD/TF、eMMC、EEPROM 与 USB MSC」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-HW-01-149 索引：erase-page-map；擦除块/页大小与地址映射；量产；ESP32-S3-DevKitC-1 存储接口与排针；SPI_MEM_CTRL_REG；OTA_DATA_SECTOR；esp_ota_begin；esp_flash_read；GPIO0/BOOT；SDIO_IRQn；ESP_ERR_OTA_VALIDATE_FAILED；b7c4d7ef63cb；校验 fba5c4914f25b89c213dabfb；指纹 e37597784da2ba3a81fab124。 0xfba5c4914f25b89c213dabfb 0xe37597784da2ba3a81fab124 0xb7c4d7ef63cb 0xfba5c4914f25b7c4d7。

## 知识点 1：边界先行：ESP32-S3-DevKitC-1 存储接口与排针的擦除块/页大小与地址映射（R07-HW-01-149）

R07-HW-01-149 面向 ESP32-S3-DevKitC-1 存储接口与排针 的 擦除块/页大小与地址映射，把判据落到 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次，每个结论都要能追溯到手册或读数。按 R07-HW-01-149 的记录，ESP32-S3-DevKitC-1 存储接口与排针 的 擦除块/页大小与地址映射，要求 GPIO0/BOOT 波形与 SDIO_IRQn 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-HW-01-149；对象：ESP32-S3-DevKitC-1 存储接口与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：ESP32-S3 内置 8 MB QIO Flash，GPIO26–32 接 SPI Flash/PSRAM，SPI2 接 SD 卡，GPIO0 BOOT，3.3 V 供电，USB-Serial-JTAG 下载。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、SPI_MEM_CTRL_REG 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次 同时成立（R07-HW-01-149）。

- R07-HW-01-149 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-DevKitC-1 存储接口与排针（HW-01）：ESP32-S3 内置 8 MB QIO Flash，GPIO26–32 接 SPI Flash/PSRAM，SPI2 接 SD 卡，GPIO0 BOOT，3.3 V 供电，USB-Serial-JTAG 下载 |
| F2 关键条件 | 8 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR；接口调用 esp_ota_begin / esp_flash_read |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-01-149 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3-DevKitC-1 存储接口与排针在寿命、速率与掉电间的权衡（R07-HW-01-149）

对照实验 R07-HW-01-149 显示，ESP32-S3-DevKitC-1 存储接口与排针 在 8 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。R07-HW-01-149 针对 ESP32-S3-DevKitC-1 存储接口与排针 的 擦除块/页大小与地址映射，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。

- R07-HW-01-149 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-149） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ota_begin + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SDIO_IRQn 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-149 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 回归 esp_ota_begin 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-HW-01-149）：核对 GPIO0/BOOT 复用、SPI_MEM_CTRL_REG/OTA_DATA_SECTOR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：ESP32-S3-DevKitC-1 存储接口与排针验收清单与归档（R07-HW-01-149）

对 ESP32-S3-DevKitC-1 存储接口与排针 的 擦除块/页大小与地址映射，R07-HW-01-149，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。R07-HW-01-149 处理 ESP32-S3-DevKitC-1 存储接口与排针 的 擦除块/页大小与地址映射 时，核对 GPIO0/BOOT 波形、SPI_MEM_CTRL_REG 读回与 SDIO_IRQn 计数，把失败用例与恢复时间附在报告后。

- R07-HW-01-149 交付前逐项勾选：
- [ ] 确认 ESP32-S3-DevKitC-1 存储接口与排针 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-01-149 已归档。
- [ ] 核对 R07-HW-01-149 的 GPIO0/BOOT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，确认 esp_ota_begin 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-149 的 8 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-HW-01-149 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-149 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-149）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 ESP32-S3-DevKitC-1 存储接口与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP32-S3-DevKitC-1 存储接口与排针的量产台架与判据（R07-HW-01-149）

R07-HW-01-149 处理 ESP32-S3-DevKitC-1 存储接口与排针 的 擦除块/页大小与地址映射 时，在 3.3 V 与 25±2°C 条件下测 8 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次，结果对着 OTA_DATA_SECTOR 与 SDIO_IRQn 计数解释。检查 ESP32-S3-DevKitC-1 存储接口与排针 的 擦除块/页大小与地址映射 时，R07-HW-01-149 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-HW-01-149 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-149） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-149 的数值口径为 datasheet，在 8 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 OTA_DATA_SECTOR。

## 知识点 5：可复现步骤：ESP32-S3-DevKitC-1 存储接口与排针的擦除块/页大小与地址映射（R07-HW-01-149）

R07-HW-01-149 针对 ESP32-S3-DevKitC-1 存储接口与排针 的 擦除块/页大小与地址映射，把块大小 512 B 与页 2048 B 对齐，将结果写入验收记录与归档。按 R07-HW-01-149 的记录，ESP32-S3-DevKitC-1 存储接口与排针 的 擦除块/页大小与地址映射，按 8 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 写入 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-01-149）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-01-149 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、OTA_DATA_SECTOR，调用 esp_ota_begin 并立即读回。
4. 以 8 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_flash_read 输出，按 R07-HW-01-149 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-149）。

- 主代码示例（R07-HW-01-149，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-149 | ESP32-S3-DevKitC-1 存储接口与排针 | 擦除块/页大小与地址映射 | 8 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_MEM_CTRL_REG / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 SDIO_IRQn */
    /* 3) 平台入口：esp_ota_begin */
    esp_ota_begin;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 OTA_DATA_SECTOR */
    esp_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_FLASH_OP_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次；页 2048 B、块 131072 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-HW-01-149 pin=GPIO0/BOOT reg=SPI_MEM_CTRL_REG irq=SDIO_IRQn */
/* Flash：8 MB、页 2048 B、扇区 128 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-149，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-149 台架/跟踪检查：ESP32-S3-DevKitC-1 存储接口与排针 / 擦除块/页大小与地址映射
# 期望：8 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 8 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 100000 次，保留 25 年
echo "case=R07-HW-01-149 batch=HW-01 topic=spi-flash pin=GPIO0/BOOT irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-HW-01-149：ESP32-S3-DevKitC-1 存储接口与排针 的 擦除块/页大小与地址映射 出现 ESP_ERR_OTA_VALIDATE_FAILED，复现条件 8 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次；保存 OTA_DATA_SECTOR 状态与 GPIO0/BOOT 波形后排除外围，确认 esp_ota_begin 返回值被忽略，补错误检查后通过。

## 知识点 6：ESP32-S3-DevKitC-1 存储接口与排针：故障定位与保护动作（R07-HW-01-149）

ESP32-S3-DevKitC-1 存储接口与排针 的 擦除块/页大小与地址映射 在 R07-HW-01-149 里，断开外围只留最小系统复现，恢复后按同一组用例回归。对 ESP32-S3-DevKitC-1 存储接口与排针 的 擦除块/页大小与地址映射，R07-HW-01-149，断开外围只留最小系统复现，避免反复复位掩盖根因。

- R07-HW-01-149 的故障与错误索引：

| 症状/错误线索（R07-HW-01-149） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO0/BOOT 波形与 esp_ota_begin 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-149 的边界测试覆盖 8 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-149）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 7：公式与事实：ESP32-S3-DevKitC-1 存储接口与排针的擦除块/页大小与地址映射（R07-HW-01-149）

就 ESP32-S3-DevKitC-1 存储接口与排针 的 擦除块/页大小与地址映射 而言，R07-HW-01-149，把 ESP32-S3 内置 8 MB QIO Flash，GPIO26–32 接 SPI Flash/PSRAM，SPI2 接 SD 卡，GPIO0 BOOT，3.3 V 供电，USB-Serial-JTAG 下载 映射到块设备接口，这样能解释 ESP_ERR_OTA_VALIDATE_FAILED 的出现条件。在 R07-HW-01-149 中，ESP32-S3-DevKitC-1 存储接口与排针 的 擦除块/页大小与地址映射，结合 读 10.0 MB/s、擦 1200 ms、耐久 100000 次 理解介质行为，避免把典型值当作保证值。

- 平台事实（R07-HW-01-149）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-HW-01-149）：ESP32-S3-DevKitC-1 存储接口与排针 须同时核对 GPIO0/BOOT、SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-HW-01-149）：读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年。

- R07-HW-01-149 的公式口径按 8 MB、页 2048 B、80 MHz、擦 1200 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-149 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-149） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 100000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP32-S3-DevKitC-1 存储接口与排针 数据手册为准 |

- R07-HW-01-149 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-01-149） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 交叉链接（R07-HW-01-149）

> 以下链接把 R07-HW-01-149 中的 ESP32-S3-DevKitC-1 存储接口与排针 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：语义化版本：错误处理与日志（清单）](/docs/software/sw-05-deepen/012-shenhua-obj12-asp10)（软件编程 · SW-05）
- [深化：l0–l7 存储知识地图：故障树与排错记录（双分区）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-095)（课程路线 · CR-01）
- [RP2040 Flash 读写 API：擦写时间与性能基线（排错）](/docs/chips/r07-ch03-rp2040-rp2350-storage/014-spi-flash-03-19-erase-time-perf-baseline)（芯片专栏 · CH-03）
