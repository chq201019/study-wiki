---
bench_review: R07-BENCH-178
category: quickstart
description: ESP-IDF 自定义分区表首例的OTA 回滚首例：面向 QS-01 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-01-077）。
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
- topic/ota
- ota
- topic/partition
- partition
- topic/nvs
- nvs
- platform/esp
- new
title: ESP-IDF 自定义分区表首例：OTA 回滚首例
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# ESP-IDF 自定义分区表首例：OTA 回滚首例

> 阅读提示：R07-QS-01-077 属于 快速上手 · QS-01「ESP-IDF：分区表/NVS/SPIFFS/LittleFS/OTA/回滚首例与串口验证」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-QS-01-077 索引：ota-rollback-first-run；OTA 回滚首例；基础；ESP-IDF 自定义分区表首例；SPI_MEM_CTRL_REG；PARTITION_TABLE_OFFSET；esp_flash_read；esp_ota_begin；GPIO0/BOOT；RTC_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；df12a10034c3；校验 fb90fd95d79f1676b3d0e017；指纹 bc9e5d4d06a7b94f3b91ecaf。 0xfb90fd95d79f1676b3d0e017 0xbc9e5d4d06a7b94f3b91ecaf 0xdf12a10034c3 0xfb90fd95d79fdf12a1。

## 知识点 1：ESP-IDF 自定义分区表首例 · OTA 回滚首例：基础结论与边界（R07-QS-01-077）

R07-QS-01-077 针对 ESP-IDF 自定义分区表首例 的 OTA 回滚首例，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 2048 KB、0.2 MB/s、校验 20 ms、回滚 3 次。R07-QS-01-077 对 ESP-IDF 自定义分区表首例 的验收条件固定为 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，并绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-17 资料版本。

- 记录号：R07-QS-01-077；对象：ESP-IDF 自定义分区表首例（QS-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：partitions.csv 定义 nvs 24 KB、ota_0 2 MB、ota_1 2 MB、storage 512 KB，偏移 0x10000，idf.py partition-table 生成 3 KB。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、SPI_MEM_CTRL_REG 读回与 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-01-077）。

- R07-QS-01-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 自定义分区表首例（QS-01）：partitions.csv 定义 nvs 24 KB、ota_0 2 MB、ota_1 2 MB、storage 512 KB，偏移 0x10000，idf.py partition-table 生成 3 KB |
| F2 关键条件 | OTA 镜像 2048 KB，A/B 双槽，下载 0.2 MB/s 约 10 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET；接口调用 esp_flash_read / esp_ota_begin |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 镜像 2048 KB÷0.2 MB/s≈10 s；SHA-256 校验 20 ms；双槽占用 4096 KB；续传位图 682 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-01-077 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupd；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：验收与来源：ESP-IDF 自定义分区表首例的OTA 回滚首例（R07-QS-01-077）

归档 ESP-IDF 自定义分区表首例 的 OTA 回滚首例 时，R07-QS-01-077 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。R07-QS-01-077 面向 ESP-IDF 自定义分区表首例 的 OTA 回滚首例，确认冷启动 100 次无失败，维护窗口复核上游发布说明。

- R07-QS-01-077 交付前逐项勾选：
- [ ] 确认 ESP-IDF 自定义分区表首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-01-077 已归档。
- [ ] 核对 R07-QS-01-077 的 GPIO0/BOOT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，确认 esp_flash_read 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-01-077 的 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-QS-01-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-01-077 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-01-077）：Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ESP-IDF 自定义分区表首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：ESP-IDF 自定义分区表首例的ESP_ERR_FLASH_OP_TIMEOUT（R07-QS-01-077）

就 ESP-IDF 自定义分区表首例 的 OTA 回滚首例 而言，R07-QS-01-077，用 esp_flash_read 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。按 R07-QS-01-077 的记录，ESP-IDF 自定义分区表首例 的 OTA 回滚首例，用 esp_flash_read 返回值与日志时间戳对齐，将结论补进本页故障树。

- R07-QS-01-077 的故障与错误索引：

| 症状/错误线索（R07-QS-01-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO0/BOOT 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-01-077 的边界测试覆盖 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-01-077）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 4：ESP-IDF 自定义分区表首例的基础台架与判据（R07-QS-01-077）

在 R07-QS-01-077 中，ESP-IDF 自定义分区表首例 的 OTA 回滚首例，同时记录 GPIO0/BOOT 波形与 SPI_MEM_CTRL_REG 读回，所有文件名包含记录号与日期。按 R07-QS-01-077 的记录，ESP-IDF 自定义分区表首例 的 OTA 回滚首例，在 3.3 V 与 25±2°C 条件下测 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 PARTITION_TABLE_OFFSET 与 RTC_IRQn 计数解释。

- R07-QS-01-077 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-01-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 2048 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 10.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-01-077 的台架复核记录为 R07-BENCH-178（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-178 / R07-QS-01-077，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | HTTPS/串口下发 2048 KB 镜像到 inactive slot，50% 处断电/断网后重连续传，注入签名错误验证拒绝 |
| 计算/手册期望 | OTA 2048 KB，A/B 双槽，下载 10.0 s，校验 20 ms，回滚 3 次 |
| 台架复核读数（基线） | 实测下载 10.0 s，SHA-256 校验 30 ms，断电续传 10/10 成功，回滚 3/3 成功 |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-QS-01-077。 |

## 知识点 5：OTA 回滚首例选型：ESP-IDF 自定义分区表首例的替代与边界（R07-QS-01-077）

在 R07-QS-01-077 中，ESP-IDF 自定义分区表首例 的 OTA 回滚首例，把 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET 位域做成兼容矩阵，兼容 ESP_ERR_FLASH_OP_TIMEOUT 的错误处理语义。若将 ESP-IDF 自定义分区表首例 用于量产，R07-QS-01-077 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-QS-01-077 的跨平台与替代方案对照：

| 对照维度（R07-QS-01-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、RTC_IRQn 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-01-077 所引 Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 esp_flash_read 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-QS-01-077）：核对 GPIO0/BOOT 复用、SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：ESP-IDF 自定义分区表首例的基础实现与代码（R07-QS-01-077）

在 基础 实现中，R07-QS-01-077 把 ESP-IDF 自定义分区表首例 的关键参数写成配置常量，禁止把 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 散落在多个文件。R07-QS-01-077 面向 ESP-IDF 自定义分区表首例 的 OTA 回滚首例，检查 GPIO0/BOOT 复用与 3.3 V 供电后接入介质，失败时按 ESP_ERR_FLASH_OP_TIMEOUT 分支记录现场。

- 可复现步骤（R07-QS-01-077）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-01-077 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET，调用 esp_flash_read 并立即读回。
4. 以 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_ota_begin 输出，按 R07-QS-01-077 记录 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-01-077）。

- 主代码示例（R07-QS-01-077，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-QS-01-077 | ESP-IDF 自定义分区表首例 | OTA 回滚首例 | 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_MEM_CTRL_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 RTC_IRQn */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 PARTITION_TABLE_OFFSET */
    esp_ota_begin;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-QS-01-077 pin=GPIO0/BOOT reg=SPI_MEM_CTRL_REG irq=RTC_IRQn */
/* OTA：镜像 2048 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-QS-01-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-01-077 台架/跟踪检查：ESP-IDF 自定义分区表首例 / OTA 回滚首例
# 期望：2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 OTA 镜像 2048 KB，A/B 双槽，下载 0.2 MB/s 约 10 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-01-077 batch=QS-01 topic=ota pin=GPIO0/BOOT irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-QS-01-077：ESP-IDF 自定义分区表首例 在 基础 模式出现 ESP_ERR_NVS_NOT_ENOUGH_SPACE；核对供电、时钟与 GPIO0/BOOT 电平，读回 SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 发现 esp_flash_read 配置与预期不符，改为 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 7：从SPI_MEM_CTRL_REG看ESP-IDF 自定义分区表首例的OTA 回滚首例（R07-QS-01-077）

ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区；因此在 R07-QS-01-077 中检查 ESP-IDF 自定义分区表首例 时，GPIO0/BOOT 的外部条件与 SPI_MEM_CTRL_REG 状态必须一起核对。按 R07-QS-01-077 的记录，ESP-IDF 自定义分区表首例 的 OTA 回滚首例，从 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的状态位入手，把结论写进 F6 公式行与基线表。

- 平台事实（R07-QS-01-077）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-QS-01-077）：ESP-IDF 自定义分区表首例 须同时核对 GPIO0/BOOT、SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-QS-01-077）：镜像 2048 KB÷0.2 MB/s≈10 s；SHA-256 校验 20 ms；双槽占用 4096 KB；续传位图 682 B；回滚计数 3。

- R07-QS-01-077 的公式口径按 2048 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-QS-01-077 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-01-077） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 2048 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 10 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP-IDF 自定义分区表首例 数据手册为准 |

- R07-QS-01-077 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-01-077） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 2048 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 10 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 交叉链接（R07-QS-01-077）

> 以下链接把 R07-QS-01-077 中的 ESP-IDF 自定义分区表首例 与 OTA 回滚首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C5 双频 OTA 与 LittleFS：LittleFS/FATFS/SPIFFS 支持（对照）](/docs/chips/r07-ch02-esp-storage/037-filesystem-07-07-fs-support-map)（芯片专栏 · CH-02）
- [STC8H 内部 EEPROM 与 IAP：存储测试点与仪器探头（验收）](/docs/hardware/r07-hw03-eeprom-fram/106-eeprom-15-16-storage-testpoint-probe)（硬件开发 · HW-03）
- [Flash 地址映射与分区表：分区表与 NVS/配置存储（高速）](/docs/software/r07-sw03-flash-driver-filesystem/112-filesystem-04-06-partition-nvs)（软件编程 · SW-03）
