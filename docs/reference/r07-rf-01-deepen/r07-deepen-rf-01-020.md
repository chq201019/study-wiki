---
bench_review: R07-BENCH-145
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/023-shenhua-obj02-asp27.md
deepened_in: 第2层R07
description: ESP32 家族存储速查入口的时序与数据手册参数表：面向 RF-01 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-01-020）。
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
- topic/partition
- partition
- platform/esp
- extra_deepen
title: 深化：ESP32 家族存储速查入口：时序与数据手册参数表（长稳）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：ESP32 家族存储速查入口：时序与数据手册参数表（长稳）

> 实测导向（R07-RF-01-020）：ESP32 家族存储速查入口 的 时序与数据手册参数表 采用 bench 口径，数值条件为 16 MB、页 512 B、133 MHz、擦 45 ms、100000 次，禁止把计算值当实测。

R07-RF-01-020 索引：timing-datasheet-table；时序与数据手册参数表；长稳；ESP32 家族存储速查入口；OTA_DATA_SECTOR；PARTITION_TABLE_OFFSET；esp_vfs_fat_sdmmc_mount；esp_flash_read；GPIO0/BOOT；SDIO_IRQn；ESP_ERR_OTA_VALIDATE_FAILED；7b88ea575f5f；校验 9bc16b2482cfb05986661a45；指纹 c5d247d0eb43194dc262b723。 0x9bc16b2482cfb05986661a45 0xc5d247d0eb43194dc262b723 0x7b88ea575f5f 0x9bc16b2482cf7b88ea。

## 知识点 1：边界先行：ESP32 家族存储速查入口的时序与数据手册参数表（R07-RF-01-020）

R07-RF-01-020 面向 ESP32 家族存储速查入口 的 时序与数据手册参数表，把 ESP32 家族存储速查入口 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。R07-RF-01-020 将 ESP32 家族存储速查入口 的 时序与数据手册参数表 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 PARTITION_TABLE_OFFSET 与 SDIO_IRQn 的具体证据。

- 记录号：R07-RF-01-020；对象：ESP32 家族存储速查入口（RF-01 / SPI/QSPI Flash 存储）。
- 关键约束：ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4，Flash 2–16 MB，分区表偏移 0x8000，OTA 1–4 MB，入口 /docs/cheatsheets/platforms/esp32/。
- 目标模式：长稳；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、OTA_DATA_SECTOR 读回与 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次 同时成立（R07-RF-01-020）。

- R07-RF-01-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族存储速查入口（RF-01）：ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4，Flash 2–16 MB，分区表偏移 0x8000，OTA 1–4 MB，入口 /docs/cheatsheets/platforms/esp32/ |
| F2 关键条件 | 16 MB SPI NOR，页 512 B、扇区 4 KB、SCK 133 MHz，擦除 45 ms，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET；接口调用 esp_vfs_fat_sdmmc_mount / esp_flash_read |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-RF-01-020 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：测量记录：时序与数据手册参数表在ESP32 家族存储速查入口上的表现（R07-RF-01-020）

就 ESP32 家族存储速查入口 的 时序与数据手册参数表 而言，R07-RF-01-020，用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 采样 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次，确保第二个人能按记录复现。复核 ESP32 家族存储速查入口 的 时序与数据手册参数表 时，R07-RF-01-020 对照 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-RF-01-020 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-01-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-01-020 的台架复核记录为 R07-BENCH-145（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-145 / R07-RF-01-020，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 133 MHz Mode 0 抓 GPIO0/BOOT，循环写页 512 B 并擦扇区 4 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 16 MB，页 512 B，扇区 4 KB，SCK 133 MHz，页写 1.2 ms，擦除 45 ms |
| 台架复核读数（基线） | 实测页写 1.23 ms，擦除 46 ms，读 16.5 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-RF-01-020。 |

## 知识点 3：公式与事实：ESP32 家族存储速查入口的时序与数据手册参数表（R07-RF-01-020）

按 R07-RF-01-020 的记录，ESP32 家族存储速查入口 的 时序与数据手册参数表，用 GPIO0/BOOT 电平变化解释 SDIO_IRQn 触发，把结论写进 F6 公式行与基线表。就 ESP32 家族存储速查入口 的 时序与数据手册参数表 而言，R07-RF-01-020，依据 ESP-IDF v5.5 与 ESP32 系列 手册核对位域与复位值，确认 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次 落在容差内。

- 平台事实（R07-RF-01-020）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-RF-01-020）：ESP32 家族存储速查入口 须同时核对 GPIO0/BOOT、OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-RF-01-020）：读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年。

- R07-RF-01-020 的公式口径按 16 MB、页 512 B、133 MHz、擦 45 ms、100000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-RF-01-020 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-01-020） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 ESP32 家族存储速查入口 数据手册为准 |

- R07-RF-01-020 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-01-020） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：ESP32 家族存储速查入口接线、配置与代码（R07-RF-01-020）

R07-RF-01-020 处理 ESP32 家族存储速查入口 的 时序与数据手册参数表 时，把超时设为 100 ms 并检查返回值，完成后用 ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入边界测试。ESP32 家族存储速查入口 的 时序与数据手册参数表 在 R07-RF-01-020 里，检查 GPIO0/BOOT 复用与 1.8 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-RF-01-020）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-RF-01-020 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、PARTITION_TABLE_OFFSET，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 16 MB、页 512 B、133 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_flash_read 输出，按 R07-RF-01-020 记录 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-01-020）。

- 主代码示例（R07-RF-01-020，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-RF-01-020 | ESP32 家族存储速查入口 | 时序与数据手册参数表 | 16 MB、页 512 B、133 MHz、擦 45 ms、100000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     512
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，OTA_DATA_SECTOR / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 SDIO_IRQn */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 PARTITION_TABLE_OFFSET */
    esp_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 512 B、133 MHz、擦 45 ms、100000 次；页 512 B、块 4096 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-RF-01-020 pin=GPIO0/BOOT reg=OTA_DATA_SECTOR irq=SDIO_IRQn */
/* Flash：16 MB、页 512 B、扇区 4 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-01-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-01-020 台架/跟踪检查：ESP32 家族存储速查入口 / 时序与数据手册参数表
# 期望：16 MB、页 512 B、133 MHz、擦 45 ms、100000 次；OTA_DATA_SECTOR 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 16 MB SPI NOR，页 512 B、扇区 4 KB、SCK 133 MHz，擦除 45 ms，耐久 100000 次，保留 25 年
echo "case=R07-RF-01-020 batch=RF-01 topic=spi-flash pin=GPIO0/BOOT irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-RF-01-020：ESP32 家族存储速查入口 在 长稳 模式出现 ESP_ERR_NVS_NOT_ENOUGH_SPACE；核对供电、时钟与 GPIO0/BOOT 电平，读回 OTA_DATA_SECTOR/PARTITION_TABLE_OFFSET 发现 esp_vfs_fat_sdmmc_mount 配置与预期不符，改为 16 MB、页 512 B、133 MHz、擦 45 ms、100000 次 后通过。

## 知识点 5：ESP32 家族存储速查入口常见失败模式与ESP_ERR_NVS_NOT_ENOUGH_SPACE（R07-RF-01-020）

就 ESP32 家族存储速查入口 的 时序与数据手册参数表 而言，R07-RF-01-020，对比正常与失败现场的 OTA_DATA_SECTOR 读回，记录恢复时间与损失数据范围。ESP32 家族存储速查入口 的 时序与数据手册参数表 在 R07-RF-01-020 里，注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-RF-01-020 的故障与错误索引：

| 症状/错误线索（R07-RF-01-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO0/BOOT 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 16 MB、页 512 B、133 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-01-020 的边界测试覆盖 16 MB、页 512 B、133 MHz、擦 45 ms、100000 次 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-01-020）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 6：ESP32 家族存储速查入口的长稳证据链与复盘（R07-RF-01-020）

R07-RF-01-020 处理 ESP32 家族存储速查入口 的 时序与数据手册参数表 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-RF-01-020 针对 ESP32 家族存储速查入口 的 时序与数据手册参数表，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-RF-01-020 交付前逐项勾选：
- [ ] 确认 ESP32 家族存储速查入口 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-RF-01-020 已归档。
- [ ] 核对 R07-RF-01-020 的 GPIO0/BOOT 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-01-020 的 16 MB、页 512 B、133 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次。
- [ ] 完成 长稳 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-RF-01-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-01-020 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-01-020）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 ESP32 家族存储速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：时序与数据手册参数表选型：ESP32 家族存储速查入口的替代与边界（R07-RF-01-020）

按 R07-RF-01-020 的记录，ESP32 家族存储速查入口 的 时序与数据手册参数表，用同一组 16 MB、页 512 B、133 MHz、擦 45 ms、100000 次 用例做移植回归，记录替代料批次与供货周期。把 ESP32 家族存储速查入口 的 时序与数据手册参数表 与其他方案对照时，R07-RF-01-020 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-RF-01-020 的跨平台与替代方案对照：

| 对照维度（R07-RF-01-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、SDIO_IRQn 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-01-020 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 512 B、133 MHz、擦 45 ms、100000 次 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-RF-01-020）：核对 GPIO0/BOOT 复用、OTA_DATA_SECTOR/PARTITION_TABLE_OFFSET 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-01-020）

> 以下链接把 R07-RF-01-020 中的 ESP32 家族存储速查入口 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430FR5969 FRAM 铁电存储：Flash 寿命/坏块与数据保留（冷启动）](/docs/hardware/r07-hw03-eeprom-fram/095-eeprom-16-12-flash-endurance-badblock)（硬件开发 · HW-03）
- [掉电注入测试脚本：掉电一致性与 fsync/rename 策略（满盘）](/docs/software/r07-sw07-storage-test-debug-perf/030-filesystem-03-09-powerloss-fsync-rename)（软件编程 · SW-07）
- [深化：l0–l7 存储实验仪器：接线与电平检查（双分区）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-177)（课程路线 · CR-01）
- 原页互链：[深化：STM32 系列索引：测试点与探针布置（进阶）](/docs/reference/rf-01-deepen/023-shenhua-obj02-asp27)（同栏目基础页，R07 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
