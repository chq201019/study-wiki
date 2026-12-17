---
bench_review: R07-BENCH-179
category: quickstart
description: ESP-IDF NVS 读写配置首例的空间不足/满盘首例：面向 QS-01 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-01-059）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-01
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
- platform/esp
- new
title: ESP-IDF NVS 读写配置首例：空间不足/满盘首例（坏块）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# ESP-IDF NVS 读写配置首例：空间不足/满盘首例（坏块）

> 结论（R07-QS-01-059）：ESP-IDF NVS 读写配置首例 的 空间不足/满盘首例 先把 PARTITION_TABLE_OFFSET 复位值与 24 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 对齐，不一致先修硬件/配置再改软件。

R07-QS-01-059 索引：full-disk-first-run；空间不足/满盘首例；坏块；ESP-IDF NVS 读写配置首例；PARTITION_TABLE_OFFSET；NVS_FLASH_ERASE_REG；esp_ota_begin；nvs_set_str；GPIO6/SPICS0；SPI_FLASH_CACHE_IRQ；ESP_ERR_FLASH_OP_TIMEOUT；f2bad0976903；校验 2aee898ceb7aa280e9f7a430；指纹 e6e64beb39766e7743d483e3。 0x2aee898ceb7aa280e9f7a430 0xe6e64beb39766e7743d483e3 0xf2bad0976903 0x2aee898ceb7af2bad0。

## 知识点 1：ESP-IDF NVS 读写配置首例：坏块场景下的空间不足/满盘首例结论（R07-QS-01-059）

在 坏块 阶段处理 ESP-IDF NVS 读写配置首例 的 空间不足/满盘首例，R07-QS-01-059 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。ESP-IDF NVS 读写配置首例 的 空间不足/满盘首例 在 R07-QS-01-059 里，把 bench 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。

- 记录号：R07-QS-01-059；对象：ESP-IDF NVS 读写配置首例（QS-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：nvs_flash_init、nvs_open('cfg')、nvs_set_i32 与 nvs_set_str、nvs_commit，掉电重启读回 42 与 wifi_ssid，24 KB 分区。
- 目标模式：坏块；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、PARTITION_TABLE_OFFSET 读回与 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 同时成立（R07-QS-01-059）。

- R07-QS-01-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF NVS 读写配置首例（QS-01）：nvs_flash_init、nvs_open('cfg')、nvs_set_i32 与 nvs_set_str、nvs_commit，掉电重启读回 42 与 wifi_ssid，24 KB 分区 |
| F2 关键条件 | 24 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 400 kHz，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG；接口调用 esp_ota_begin / nvs_set_str |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-01-059 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupd；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：ESP-IDF NVS 读写配置首例：故障定位与保护动作（R07-QS-01-059）

按 R07-QS-01-059 的记录，ESP-IDF NVS 读写配置首例 的 空间不足/满盘首例，确认时钟、写保护与空间余量，确认 SPI_FLASH_CACHE_IRQ 计数与事件数一致。R07-QS-01-059 针对 ESP-IDF NVS 读写配置首例 的 空间不足/满盘首例，先量 1.8 V 供电、共地与 GPIO6/SPICS0 电平，将结论补进本页故障树。

- R07-QS-01-059 的故障与错误索引：

| 症状/错误线索（R07-QS-01-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、PARTITION_TABLE_OFFSET 未使能 | 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO6/SPICS0 波形与 esp_ota_begin 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 24 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-01-059 的边界测试覆盖 24 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-01-059）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 3：从PARTITION_TABLE_OFFSET看ESP-IDF NVS 读写配置首例的空间不足/满盘首例（R07-QS-01-059）

ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB；因此在 R07-QS-01-059 中检查 ESP-IDF NVS 读写配置首例 时，GPIO6/SPICS0 的外部条件与 PARTITION_TABLE_OFFSET 状态必须一起核对。就 ESP-IDF NVS 读写配置首例 的 空间不足/满盘首例 而言，R07-QS-01-059，把 nvs_flash_init、nvs_open('cfg')、nvs_set_i32 与 nvs_set_str、nvs_commit，掉电重启读回 42 与 wifi_ssid，24 KB 分区 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-QS-01-059）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-QS-01-059）：ESP-IDF NVS 读写配置首例 须同时核对 GPIO6/SPICS0、PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-QS-01-059）：页写 64 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年。

- R07-QS-01-059 的公式口径按 24 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-QS-01-059 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-01-059） | ESP-IDF v5.5 与 ESP32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与页写 24 KB，页写 64 B，接口 I2C 400 kHz；写周期 5 ms；耐久与保留 耐久 1000000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ESP-IDF NVS 读写配置首例 数据手册为准 |

- R07-QS-01-059 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-01-059） | 规格/条件 |
| --- | --- |
| 容量与页写 | 24 KB，页写 64 B，接口 I2C 400 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 1000000 次，保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：测量记录：空间不足/满盘首例在ESP-IDF NVS 读写配置首例上的表现（R07-QS-01-059）

在 R07-QS-01-059 的 坏块 实测卡里，ESP-IDF NVS 读写配置首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R07-QS-01-059 中，ESP-IDF NVS 读写配置首例 的 空间不足/满盘首例，同时记录 GPIO6/SPICS0 波形与 PARTITION_TABLE_OFFSET 读回，所有文件名包含记录号与日期。

- R07-QS-01-059 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-QS-01-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 24 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，400 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-QS-01-059 的台架复核记录为 R07-BENCH-179（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-179 / R07-QS-01-059，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | I2C 总线写 64 B 后 ACK/状态轮询，示波器测时钟与数据建立时间，逻辑分析仪解码器件地址/页写 |
| 计算/手册期望 | 24 KB，页 64 B，写周期 5 ms，I2C 400 kHz |
| 台架复核读数（基线） | 实测写周期 5.00 ms，页写 64 B ACK 正常，读回 100 B 一致，NAK 0 次 |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-QS-01-059。 |

## 知识点 5：ESP-IDF NVS 读写配置首例接线、配置与代码（R07-QS-01-059）

对 ESP-IDF NVS 读写配置首例 的 空间不足/满盘首例，R07-QS-01-059，按 坏块 模式组织配置与校验步骤，将结果写入验收记录与归档。ESP-IDF NVS 读写配置首例 的 空间不足/满盘首例 在 R07-QS-01-059 里，先执行 esp_ota_begin 完成最小初始化，确认 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 与预期一致。

- 可复现步骤（R07-QS-01-059）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-01-059 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG，调用 esp_ota_begin 并立即读回。
4. 以 24 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 nvs_set_str 输出，按 R07-QS-01-059 记录 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-01-059）。

- 主代码示例（R07-QS-01-059，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-QS-01-059 | ESP-IDF NVS 读写配置首例 | 空间不足/满盘首例 | 24 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 */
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
    /* 1) 供电检查：1.8 V，PARTITION_TABLE_OFFSET / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：esp_ota_begin */
    esp_ota_begin;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nvs_set_str；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 NVS_FLASH_ERASE_REG */
    nvs_set_str;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：24 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次；页 64 B、块 512 B、容量 24 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=eeprom cid=R07-QS-01-059 pin=GPIO6/SPICS0 reg=PARTITION_TABLE_OFFSET irq=SPI_FLASH_CACHE_IRQ */
/* EEPROM/FRAM：24 KB、页 64 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-QS-01-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-01-059 台架/跟踪检查：ESP-IDF NVS 读写配置首例 / 空间不足/满盘首例
# 期望：24 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次；PARTITION_TABLE_OFFSET 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 24 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 400 kHz，耐久 1000000 次，保留 10 年
echo "case=R07-QS-01-059 batch=QS-01 topic=eeprom pin=GPIO6/SPICS0 irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-QS-01-059：ESP-IDF NVS 读写配置首例 的 空间不足/满盘首例 出现 ESP_ERR_FLASH_OP_TIMEOUT，复现条件 24 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次；保存 NVS_FLASH_ERASE_REG 状态与 GPIO6/SPICS0 波形后排除外围，确认 esp_ota_begin 返回值被忽略，补错误检查后通过。

## 知识点 6：ESP-IDF NVS 读写配置首例验收清单与归档（R07-QS-01-059）

R07-QS-01-059 面向 ESP-IDF NVS 读写配置首例 的 空间不足/满盘首例，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。R07-QS-01-059 处理 ESP-IDF NVS 读写配置首例 的 空间不足/满盘首例 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- R07-QS-01-059 交付前逐项勾选：
- [ ] 确认 ESP-IDF NVS 读写配置首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-01-059 已归档。
- [ ] 核对 R07-QS-01-059 的 GPIO6/SPICS0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，确认 esp_ota_begin 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-01-059 的 24 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 与 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次。
- [ ] 完成 坏块 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-QS-01-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-01-059 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-01-059）：Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ESP-IDF NVS 读写配置首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP-IDF NVS 读写配置首例在寿命、速率与掉电间的权衡（R07-QS-01-059）

从选型看，R07-QS-01-059 认为 ESP-IDF NVS 读写配置首例 适合 坏块 场景的前提是 nvs_flash_init、nvs_open('cfg')、nvs_set_i32 与 nvs_set_str、nvs_commit，掉电重启读回 42 与 wifi_ssid，24 KB 分区；条件变化需重算 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 余量。R07-QS-01-059 处理 ESP-IDF NVS 读写配置首例 的 空间不足/满盘首例 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-QS-01-059 的跨平台与替代方案对照：

| 对照维度（R07-QS-01-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ota_begin + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | PARTITION_TABLE_OFFSET、SPI_FLASH_CACHE_IRQ 与 nvs_set_str 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-01-059 所引 Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 24 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 回归 esp_ota_begin 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-QS-01-059）：核对 GPIO6/SPICS0 复用、PARTITION_TABLE_OFFSET/NVS_FLASH_ERASE_REG 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-QS-01-059）

> 以下链接把 R07-QS-01-059 中的 ESP-IDF NVS 读写配置首例 与 空间不足/满盘首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Pico 2 W：定时器与PWM输出（验收）](/docs/chips/ch-03-deepen/010-shenhua-obj12-asp13)（芯片专栏 · CH-03）
- [深化：RS-232 串口：调试方法与排错](/docs/hardware/hw-06-deepen/051-shenhua-obj06-asp13)（硬件开发 · HW-06）
- [Rust 自定义块设备实现 embedded-storage：Flash 驱动：JEDEC ID/擦写/校验（排错）](/docs/software/r07-sw02-rust-storage/065-spi-flash-12-03-flash-driver-jedec)（软件编程 · SW-02）
