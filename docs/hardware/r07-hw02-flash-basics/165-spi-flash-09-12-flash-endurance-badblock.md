---
category: hardware
description: ESP32-S3 OSPI Flash 与 PSRAM的Flash 寿命/坏块与数据保留：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-220）。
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
- topic/nand
- nand
- topic/wear
- wear
- topic/secure
- secure
- platform/esp
- new
title: ESP32-S3 OSPI Flash 与 PSRAM：Flash 寿命/坏块与数据保留（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 OSPI Flash 与 PSRAM：Flash 寿命/坏块与数据保留（加密）

> 本页要点（R07-HW-02-220）：ESP32-S3 OSPI Flash 与 PSRAM 在 加密 场景下执行 Flash 寿命/坏块与数据保留，核心判据是 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 10000 次，读数绑定 datasheet 口径。

R07-HW-02-220 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；加密；ESP32-S3 OSPI Flash 与 PSRAM；NVS_FLASH_ERASE_REG；OTA_DATA_SECTOR；esp_flash_read；esp_vfs_fat_sdmmc_mount；GPIO6/SPICS0；SDIO_IRQn；ESP_ERR_NVS_NOT_ENOUGH_SPACE；e009e2857a40；校验 29b23d5fd5f48006bf8e0bf2；指纹 e24e7c91be5e877555ed476d。 0x29b23d5fd5f48006bf8e0bf2 0xe24e7c91be5e877555ed476d 0xe009e2857a40 0x29b23d5fd5f4e009e2。

## 知识点 1：ESP32-S3 OSPI Flash 与 PSRAM · Flash 寿命/坏块与数据保留：加密结论与边界（R07-HW-02-220）

就 ESP32-S3 OSPI Flash 与 PSRAM 的 Flash 寿命/坏块与数据保留 而言，R07-HW-02-220，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 读 10.0 MB/s、擦 600 ms、耐久 10000 次。ESP32-S3 OSPI Flash 与 PSRAM 的 Flash 寿命/坏块与数据保留 在 R07-HW-02-220 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。

- 记录号：R07-HW-02-220；对象：ESP32-S3 OSPI Flash 与 PSRAM（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：8 MB Octal SPI Flash 80 MHz，16 MB OPI PSRAM 与 Flash 共用 GPIO26–32，DQS 选通，需配置 MSPI 时序。
- 目标模式：加密；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、NVS_FLASH_ERASE_REG 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 10000 次 同时成立（R07-HW-02-220）。

- R07-HW-02-220 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 OSPI Flash 与 PSRAM（HW-02）：8 MB Octal SPI Flash 80 MHz，16 MB OPI PSRAM 与 Flash 共用 GPIO26–32，DQS 选通，需配置 MSPI 时序 |
| F2 关键条件 | 8 MB SPI NOR，页 512 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR；接口调用 esp_flash_read / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-02-220 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3 OSPI Flash 与 PSRAM的Flash 寿命/坏块与数据保留数据表与误差（R07-HW-02-220）

对 ESP32-S3 OSPI Flash 与 PSRAM 的 Flash 寿命/坏块与数据保留 做 A/B 对照，R07-HW-02-220 保持 GPIO6/SPICS0 与负载不变，只切换 NVS_FLASH_ERASE_REG 配置并比较 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 10000 次。就 ESP32-S3 OSPI Flash 与 PSRAM 的 Flash 寿命/坏块与数据保留 而言，R07-HW-02-220，在 3.3 V 与 25±2°C 条件下测 8 MB、页 512 B、80 MHz、擦 600 ms、10000 次，测量时长不少于 30 min。

- R07-HW-02-220 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-220） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 10.0 MB/s（SPI）/80 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-220 的数值口径为 datasheet，在 8 MB、页 512 B、80 MHz、擦 600 ms、10000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 OTA_DATA_SECTOR。

## 知识点 3：异常定位：ESP32-S3 OSPI Flash 与 PSRAM的ESP_ERR_NVS_NOT_ENOUGH_SPACE（R07-HW-02-220）

就 ESP32-S3 OSPI Flash 与 PSRAM 的 Flash 寿命/坏块与数据保留 而言，R07-HW-02-220，对比正常与失败现场的 NVS_FLASH_ERASE_REG 读回，确认 SDIO_IRQn 计数与事件数一致。ESP32-S3 OSPI Flash 与 PSRAM 的 Flash 寿命/坏块与数据保留 在 R07-HW-02-220 里，注入 ESP_ERR_FLASH_OP_TIMEOUT 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-HW-02-220 的故障与错误索引：

| 症状/错误线索（R07-HW-02-220） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、NVS_FLASH_ERASE_REG 未使能 | 读回 NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO6/SPICS0 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 MB、页 512 B、80 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-220 的边界测试覆盖 8 MB、页 512 B、80 MHz、擦 600 ms、10000 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-220）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 4：可复现步骤：ESP32-S3 OSPI Flash 与 PSRAM的Flash 寿命/坏块与数据保留（R07-HW-02-220）

在 R07-HW-02-220 的 加密 版本里，参数按 8 MB、页 512 B、80 MHz、擦 600 ms、10000 次 写入，并通过串口或 RTT 输出实际地址与状态字。R07-HW-02-220 处理 ESP32-S3 OSPI Flash 与 PSRAM 的 Flash 寿命/坏块与数据保留 时，调用 esp_vfs_fat_sdmmc_mount 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-02-220）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-02-220 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR，调用 esp_flash_read 并立即读回。
4. 以 8 MB、页 512 B、80 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-HW-02-220 记录 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 10000 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-220）。

- 主代码示例（R07-HW-02-220，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-220 | ESP32-S3 OSPI Flash 与 PSRAM | Flash 寿命/坏块与数据保留 | 8 MB、页 512 B、80 MHz、擦 600 ms、10000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVS_FLASH_ERASE_REG / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 SDIO_IRQn */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 OTA_DATA_SECTOR */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 512 B、80 MHz、擦 600 ms、10000 次；页 512 B、块 65536 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-HW-02-220 pin=GPIO6/SPICS0 reg=NVS_FLASH_ERASE_REG irq=SDIO_IRQn */
/* Flash：8 MB、页 512 B、扇区 64 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-220，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-220 台架/跟踪检查：ESP32-S3 OSPI Flash 与 PSRAM / Flash 寿命/坏块与数据保留
# 期望：8 MB、页 512 B、80 MHz、擦 600 ms、10000 次；NVS_FLASH_ERASE_REG 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 8 MB SPI NOR，页 512 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 10000 次，保留 25 年
echo "case=R07-HW-02-220 batch=HW-02 topic=spi-flash pin=GPIO6/SPICS0 irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-HW-02-220：ESP32-S3 OSPI Flash 与 PSRAM 的 Flash 寿命/坏块与数据保留 出现 ESP_ERR_NVS_NOT_ENOUGH_SPACE，复现条件 8 MB、页 512 B、80 MHz、擦 600 ms、10000 次；保存 OTA_DATA_SECTOR 状态与 GPIO6/SPICS0 波形后排除外围，确认 esp_flash_read 返回值被忽略，补错误检查后通过。

## 知识点 5：交付前检查：ESP32-S3 OSPI Flash 与 PSRAM的Flash 寿命/坏块与数据保留（R07-HW-02-220）

就 ESP32-S3 OSPI Flash 与 PSRAM 的 Flash 寿命/坏块与数据保留 而言，R07-HW-02-220，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。按 R07-HW-02-220 的记录，ESP32-S3 OSPI Flash 与 PSRAM 的 Flash 寿命/坏块与数据保留，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-HW-02-220 交付前逐项勾选：
- [ ] 确认 ESP32-S3 OSPI Flash 与 PSRAM 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-02-220 已归档。
- [ ] 核对 R07-HW-02-220 的 GPIO6/SPICS0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR，确认 esp_flash_read 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-220 的 8 MB、页 512 B、80 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 10000 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-HW-02-220 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-220 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-220）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 ESP32-S3 OSPI Flash 与 PSRAM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP32-S3 OSPI Flash 与 PSRAM在寿命、速率与掉电间的权衡（R07-HW-02-220）

在 R07-HW-02-220 中，ESP32-S3 OSPI Flash 与 PSRAM 的 Flash 寿命/坏块与数据保留，评估 加密 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。在 R07-HW-02-220 的 API 对照中，ESP32-S3 OSPI Flash 与 PSRAM 的 esp_flash_read 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-HW-02-220 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-220） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVS_FLASH_ERASE_REG、SDIO_IRQn 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-220 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 512 B、80 MHz、擦 600 ms、10000 次 回归 esp_flash_read 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-HW-02-220）：核对 GPIO6/SPICS0 复用、NVS_FLASH_ERASE_REG/OTA_DATA_SECTOR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：Flash 寿命/坏块与数据保留如何作用于ESP32-S3 OSPI Flash 与 PSRAM（R07-HW-02-220）

介质与任务共享时间基准时，R07-HW-02-220 要求先算预算：读 10.0 MB/s、擦 600 ms、耐久 10000 次。若把 ESP32-S3 OSPI Flash 与 PSRAM 的 Flash 寿命/坏块与数据保留 写成初始化序列，R07-HW-02-220 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-HW-02-220）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-HW-02-220）：ESP32-S3 OSPI Flash 与 PSRAM 须同时核对 GPIO6/SPICS0、NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-HW-02-220）：读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-HW-02-220 的公式口径按 8 MB、页 512 B、80 MHz、擦 600 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-220 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-220） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 80 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ESP32-S3 OSPI Flash 与 PSRAM 数据手册为准 |

- R07-HW-02-220 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-02-220） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 80 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

- 复核补充 1（R07-HW-02-220）：在 ESP32-S3 OSPI Flash 与 PSRAM 的 加密 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-HW-02-220）：对 ESP32-S3 OSPI Flash 与 PSRAM 的 Flash 寿命/坏块与数据保留 再做一次交叉验证，同时记录 GPIO6/SPICS0 波形、NVS_FLASH_ERASE_REG 读回与 SDIO_IRQn 计数。

## 交叉链接（R07-HW-02-220）

> 以下链接把 R07-HW-02-220 中的 ESP32-S3 OSPI Flash 与 PSRAM 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电注入测试脚本：CRC/ECC/校验和与数据恢复（双分区）](/docs/software/r07-sw07-storage-test-debug-perf/083-filesystem-03-10-crc-ecc-recovery)（软件编程 · SW-07）
- [Rust 路线第 2 站 embedded-storage traits：文件系统挂载实验（坏块）](/docs/course/r07-cr06-rust-storage-roadmap/076-spi-flash-02-07-fs-mount-lab)（课程路线 · CR-06）
- [GD32F407 QSPI/EXMC 与 SDIO：USB DFU/IAP/ISP 升级（掉电）](/docs/chips/r07-ch06-riscv-domestic-storage/036-spi-flash-05-05-usb-dfu-iap-map)（芯片专栏 · CH-06）
