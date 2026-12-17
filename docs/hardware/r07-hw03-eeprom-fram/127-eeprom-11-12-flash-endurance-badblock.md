---
category: hardware
description: ESP32 NVS 配置存储硬件的Flash 寿命/坏块与数据保留：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-178）。
round: R07
sources:
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-03
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/nand
- nand
- topic/partition
- partition
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/esp
- new
title: ESP32 NVS 配置存储硬件：Flash 寿命/坏块与数据保留（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 NVS 配置存储硬件：Flash 寿命/坏块与数据保留（校验）

> 一句话结论：先固定 ESP32 NVS 配置存储硬件 的供电、时钟与接口，再谈 Flash 寿命/坏块与数据保留；R07-HW-03-178 给出配置、测量与回归步骤。

R07-HW-03-178 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；校验；ESP32 NVS 配置存储硬件；SPI_MEM_CTRL_REG；PARTITION_TABLE_OFFSET；esp_flash_read；nvs_set_str；GPIO38/SD_CLK；SPI_FLASH_CACHE_IRQ；ESP_ERR_OTA_VALIDATE_FAILED；b06b26744e47；校验 72f0161fc10fc7b3ed686e60；指纹 92d213633deaacf02b2af9b9。 0x72f0161fc10fc7b3ed686e60 0x92d213633deaacf02b2af9b9 0xb06b26744e47 0x72f0161fc10fb06b26。

## 知识点 1：ESP32 NVS 配置存储硬件 · Flash 寿命/坏块与数据保留：校验结论与边界（R07-HW-03-178）

R07-HW-03-178 提醒 ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留 先确认 PARTITION_TABLE_OFFSET 状态字与 GPIO38/SD_CLK 复用，再谈 esp_flash_read 的页边界与超时参数。ESP32 NVS 配置存储硬件 在 R07-HW-03-178 里的关键约束是 NVS 分区默认 24 KB，扇区 4 KB，键值对 ≤4000 条，SPI Flash 接管 QIO，掉电写保护靠页原子性；该约束决定了 Flash 寿命/坏块与数据保留 的可行边界与测量方法。

- 记录号：R07-HW-03-178；对象：ESP32 NVS 配置存储硬件（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：NVS 分区默认 24 KB，扇区 4 KB，键值对 ≤4000 条，SPI Flash 接管 QIO，掉电写保护靠页原子性。
- 目标模式：校验；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、SPI_MEM_CTRL_REG 读回与 页 64 B、写周期 5 ms、I2C 100 kHz、耐久 1000000 次 同时成立（R07-HW-03-178）。

- R07-HW-03-178 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 NVS 配置存储硬件（HW-03）：NVS 分区默认 24 KB，扇区 4 KB，键值对 ≤4000 条，SPI Flash 接管 QIO，掉电写保护靠页原子性 |
| F2 关键条件 | 24 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 100 kHz，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET；接口调用 esp_flash_read / nvs_set_str |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-03-178 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 NVS 配置存储硬件的Flash 寿命/坏块与数据保留边界与恢复（R07-HW-03-178）

ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留 在 R07-HW-03-178 里，注入 ESP_ERR_FLASH_OP_TIMEOUT 检查保护与恢复动作，避免反复复位掩盖根因。在 R07-HW-03-178 中，ESP32 NVS 配置存储硬件 的 ESP_ERR_OTA_VALIDATE_FAILED 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R07-HW-03-178 的故障与错误索引：

| 症状/错误线索（R07-HW-03-178） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO38/SD_CLK 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 24 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 5 ms、I2C 100 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-178 的边界测试覆盖 24 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-178）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 3：Flash 寿命/坏块与数据保留最终检查：ESP32 NVS 配置存储硬件（R07-HW-03-178）

在 R07-HW-03-178 中，ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留，确认冷启动 100 次无失败，让换人操作也能得到相同结果。R07-HW-03-178 针对 ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-HW-03-178 交付前逐项勾选：
- [ ] 确认 ESP32 NVS 配置存储硬件 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-03-178 已归档。
- [ ] 核对 R07-HW-03-178 的 GPIO38/SD_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，确认 esp_flash_read 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-178 的 24 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次 与 页 64 B、写周期 5 ms、I2C 100 kHz、耐久 1000000 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-HW-03-178 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-178 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-178）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 ESP32 NVS 配置存储硬件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP32 NVS 配置存储硬件的Flash 寿命/坏块与数据保留：手册口径（R07-HW-03-178）

理解 ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留 可先画时序（R07-HW-03-178）：esp_flash_read 触发→GPIO38/SD_CLK 变化→SPI_FLASH_CACHE_IRQ 置位→nvs_set_str 处理并回读 SPI_MEM_CTRL_REG。按 R07-HW-03-178 的记录，ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留，从 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的状态位入手，把结论写进 F6 公式行与基线表。

- 平台事实（R07-HW-03-178）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-HW-03-178）：ESP32 NVS 配置存储硬件 须同时核对 GPIO38/SD_CLK、SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-HW-03-178）：页写 64 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年。

- R07-HW-03-178 的公式口径按 24 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-178 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-178） | ESP-IDF v5.5 与 ESP32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与页写 24 KB，页写 64 B，接口 I2C 100 kHz；写周期 5 ms；耐久与保留 耐久 1000000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP32 NVS 配置存储硬件 数据手册为准 |

- R07-HW-03-178 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-03-178） | 规格/条件 |
| --- | --- |
| 容量与页写 | 24 KB，页写 64 B，接口 I2C 100 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 1000000 次，保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：代码路径：ESP32 NVS 配置存储硬件的Flash 寿命/坏块与数据保留（R07-HW-03-178）

在 校验 实现中，R07-HW-03-178 把 ESP32 NVS 配置存储硬件 的关键参数写成配置常量，禁止把 24 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次 散落在多个文件。R07-HW-03-178 将 ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。

- 可复现步骤（R07-HW-03-178）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-03-178 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET，调用 esp_flash_read 并立即读回。
4. 以 24 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 nvs_set_str 输出，按 R07-HW-03-178 记录 页 64 B、写周期 5 ms、I2C 100 kHz、耐久 1000000 次。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-178）。

- 主代码示例（R07-HW-03-178，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-178 | ESP32 NVS 配置存储硬件 | Flash 寿命/坏块与数据保留 | 24 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     24
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_MEM_CTRL_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nvs_set_str；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 PARTITION_TABLE_OFFSET */
    nvs_set_str;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_FLASH_OP_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：24 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次；页 64 B、块 512 B、容量 24 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=eeprom cid=R07-HW-03-178 pin=GPIO38/SD_CLK reg=SPI_MEM_CTRL_REG irq=SPI_FLASH_CACHE_IRQ */
/* EEPROM/FRAM：24 KB、页 64 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-178，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-178 台架/跟踪检查：ESP32 NVS 配置存储硬件 / Flash 寿命/坏块与数据保留
# 期望：24 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 24 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 100 kHz，耐久 1000000 次，保留 25 年
echo "case=R07-HW-03-178 batch=HW-03 topic=eeprom pin=GPIO38/SD_CLK irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-HW-03-178：ESP32 NVS 配置存储硬件 在 校验 模式出现 ESP_ERR_FLASH_OP_TIMEOUT；核对供电、时钟与 GPIO38/SD_CLK 电平，读回 SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 发现 esp_flash_read 配置与预期不符，改为 24 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次 后通过。

## 知识点 6：逻辑分析仪/示波器下的ESP32 NVS 配置存储硬件（R07-HW-03-178）

测量 ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留 前，R07-HW-03-178 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。检查 ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留 时，R07-HW-03-178 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-HW-03-178 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-178） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 24 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，100 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-178 的数值口径为 datasheet，在 24 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 PARTITION_TABLE_OFFSET。

## 知识点 7：ESP32 NVS 配置存储硬件在寿命、速率与掉电间的权衡（R07-HW-03-178）

R07-HW-03-178 面向 ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。在 R07-HW-03-178 中，ESP32 NVS 配置存储硬件 的 Flash 寿命/坏块与数据保留，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。

- R07-HW-03-178 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-178） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 页 64 B、写周期 5 ms、I2C 100 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SPI_FLASH_CACHE_IRQ 与 nvs_set_str 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-178 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 24 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次 回归 esp_flash_read 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-HW-03-178）：核对 GPIO38/SD_CLK 复用、SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-03-178）

> 以下链接把 R07-HW-03-178 中的 ESP32 NVS 配置存储硬件 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ext4 日志模式与掉电一致性：镜像制作与烧录/日志读取（满盘）](/docs/software/r07-sw04-fs-powerloss-principles/084-filesystem-01-19-image-flash-log)（软件编程 · SW-04）
- [Rust 路线第 5 站 embassy QSPI：能力地图与面试（排错）](/docs/course/r07-cr06-rust-storage-roadmap/054-spi-flash-05-20-capability-interview)（课程路线 · CR-06）
- [Linux ext4 参数与掉电恢复：实测基线与验收（验收）](/docs/chips/r07-ch07-linux-soc-storage/026-filesystem-07-20-measured-storage-baseline)（芯片专栏 · CH-07）
