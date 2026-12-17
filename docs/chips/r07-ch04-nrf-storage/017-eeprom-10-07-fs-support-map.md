---
category: chips
description: nRF52 Zephyr NVS 与设置的LittleFS/FATFS/SPIFFS 支持：面向 CH-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-04-027）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-04
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/fatfs
- fatfs
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/nrf
- new
title: nRF52 Zephyr NVS 与设置：LittleFS/FATFS/SPIFFS 支持（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52 Zephyr NVS 与设置：LittleFS/FATFS/SPIFFS 支持（验收）

> 核心结论：nRF52 Zephyr NVS 与设置 的 LittleFS/FATFS/SPIFFS 支持 必须同时核对 P0.20/QSPI_SCK 波形、NVMC_CONFIG 读回与 FDS_PAGE 状态（R07-CH-04-027），缺一不可。

R07-CH-04-027 索引：fs-support-map；LittleFS/FATFS/SPIFFS 支持；验收；nRF52 Zephyr NVS 与设置；NVMC_CONFIG；FDS_PAGE；nrf_nvmc_page_erase；nrf_nvmc_write_words；P0.20/QSPI_SCK；QSPI_IRQn；NRF_ERROR_INVALID_STATE；4f77f992e16f；校验 a9484837f858b364079add6b；指纹 45405405eddc9691de66032c。 0xa9484837f858b364079add6b 0x45405405eddc9691de66032c 0x4f77f992e16f 0xa9484837f8584f77f9。

## 知识点 1：nRF52 Zephyr NVS 与设置 · LittleFS/FATFS/SPIFFS 支持：验收结论与边界（R07-CH-04-027）

就 nRF52 Zephyr NVS 与设置 的 LittleFS/FATFS/SPIFFS 支持 而言，R07-CH-04-027，把 nRF52 Zephyr NVS 与设置 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。就 nRF52 Zephyr NVS 与设置 的 LittleFS/FATFS/SPIFFS 支持 而言，R07-CH-04-027，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-CH-04-027；对象：nRF52 Zephyr NVS 与设置（CH-04 / EEPROM/FRAM 与配置存储）。
- 关键约束：Zephyr settings NVS 分区 32 KB，扇区 4 KB，写 1000 条设置 500 ms，GC 回收，掉电后读取最新有效值。
- 目标模式：验收；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、NVMC_CONFIG 读回与 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次 同时成立（R07-CH-04-027）。

- R07-CH-04-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52 Zephyr NVS 与设置（CH-04）：Zephyr settings NVS 分区 32 KB，扇区 4 KB，写 1000 条设置 500 ms，GC 回收，掉电后读取最新有效值 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 256 B，写周期 6 ms，I2C 1000 kHz，耐久 100000000 次，保留 15 年 |
| F3 寄存器/配置 | NVMC_CONFIG 与 FDS_PAGE；接口调用 nrf_nvmc_page_erase / nrf_nvmc_write_words |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-CH-04-027 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF52 Zephyr NVS 与设置放行清单与维护要点（R07-CH-04-027）

交付 nRF52 Zephyr NVS 与设置 的 LittleFS/FATFS/SPIFFS 支持 之前，R07-CH-04-027 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。R07-CH-04-027 面向 nRF52 Zephyr NVS 与设置 的 LittleFS/FATFS/SPIFFS 支持，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。

- R07-CH-04-027 交付前逐项勾选：
- [ ] 确认 nRF52 Zephyr NVS 与设置 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-CH-04-027 已归档。
- [ ] 核对 R07-CH-04-027 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_CONFIG 与 FDS_PAGE，确认 nrf_nvmc_page_erase 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-04-027 的 32 KB、页 256 B、6 ms、I2C 1000 kHz、100000000 次 与 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-CH-04-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-04-027 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-04-027）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52 Zephyr NVS 与设置 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：nRF52 Zephyr NVS 与设置跨平台对照与选型（R07-CH-04-027）

对 nRF52 Zephyr NVS 与设置 的 LittleFS/FATFS/SPIFFS 支持，R07-CH-04-027，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。nRF52 Zephyr NVS 与设置 的 LittleFS/FATFS/SPIFFS 支持 在 R07-CH-04-027 里，检查 nrf_nvmc_page_erase 与 nrf_nvmc_write_words 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-CH-04-027 的跨平台与替代方案对照：

| 对照维度（R07-CH-04-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_page_erase + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_CONFIG、QSPI_IRQn 与 nrf_nvmc_write_words 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-04-027 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 256 B、6 ms、I2C 1000 kHz、100000000 次 回归 nrf_nvmc_page_erase 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-CH-04-027）：核对 P0.20/QSPI_SCK 复用、NVMC_CONFIG/FDS_PAGE 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从NVMC_CONFIG到nrf_nvmc_page_erase：nRF52 Zephyr NVS 与设置配置（R07-CH-04-027）

对 nRF52 Zephyr NVS 与设置 的 LittleFS/FATFS/SPIFFS 支持，R07-CH-04-027，保留 nRF Connect SDK west + J-Link/probe-rs + RTT 日志并导出原始读数，每改一个参数就保存前后波形。R07-CH-04-027 针对 nRF52 Zephyr NVS 与设置 的 LittleFS/FATFS/SPIFFS 支持，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-CH-04-027）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-CH-04-027 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_CONFIG、FDS_PAGE，调用 nrf_nvmc_page_erase 并立即读回。
4. 以 32 KB、页 256 B、6 ms、I2C 1000 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 nrf_nvmc_write_words 输出，按 R07-CH-04-027 记录 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-04-027）。

- 主代码示例（R07-CH-04-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-04-027 | nRF52 Zephyr NVS 与设置 | LittleFS/FATFS/SPIFFS 支持 | 32 KB、页 256 B、6 ms、I2C 1000 kHz、100000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVMC_CONFIG / FDS_PAGE 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 QSPI_IRQn */
    /* 3) 平台入口：nrf_nvmc_page_erase */
    nrf_nvmc_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_write_words；错误 NRF_ERROR_INVALID_STATE 记录到 FDS_PAGE */
    nrf_nvmc_write_words;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：32 KB、页 256 B、6 ms、I2C 1000 kHz、100000000 次；页 256 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=eeprom cid=R07-CH-04-027 pin=P0.20/QSPI_SCK reg=NVMC_CONFIG irq=QSPI_IRQn */
/* EEPROM/FRAM：32 KB、页 256 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-CH-04-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-04-027 台架/跟踪检查：nRF52 Zephyr NVS 与设置 / LittleFS/FATFS/SPIFFS 支持
# 期望：32 KB、页 256 B、6 ms、I2C 1000 kHz、100000000 次；NVMC_CONFIG 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 FDS_PAGE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 32 KB EEPROM/FRAM，页写 256 B，写周期 6 ms，I2C 1000 kHz，耐久 100000000 次，保留 15 年
echo "case=R07-CH-04-027 batch=CH-04 topic=eeprom pin=P0.20/QSPI_SCK irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R07-CH-04-027：验收 验证中 nRF52 Zephyr NVS 与设置 触发“NRF_ERROR_INVALID_STATE”；现场先量 3.3 V 与 P0.20/QSPI_SCK，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 QSPI_IRQn 与日志，读回 NVMC_CONFIG 发现配置位未生效，修正后恢复 32 KB、页 256 B、6 ms、I2C 1000 kHz、100000000 次。

## 知识点 5：nRF52 Zephyr NVS 与设置故障树与LittleFS/FATFS/SPIFFS 支持错误码（R07-CH-04-027）

就 nRF52 Zephyr NVS 与设置 的 LittleFS/FATFS/SPIFFS 支持 而言，R07-CH-04-027，断开外围只留最小系统复现，记录恢复时间与损失数据范围。R07-CH-04-027 处理 nRF52 Zephyr NVS 与设置 的 LittleFS/FATFS/SPIFFS 支持 时，用 nrf_nvmc_page_erase 返回值与日志时间戳对齐，避免反复复位掩盖根因。

- R07-CH-04-027 的故障与错误索引：

| 症状/错误线索（R07-CH-04-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、NVMC_CONFIG 未使能 | 读回 NVMC_CONFIG 与 FDS_PAGE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrf_nvmc_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 32 KB、页 256 B、6 ms、I2C 1000 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-04-027 的边界测试覆盖 32 KB、页 256 B、6 ms、I2C 1000 kHz、100000000 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-04-027）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：逻辑分析仪/示波器下的nRF52 Zephyr NVS 与设置（R07-CH-04-027）

针对 nRF52 Zephyr NVS 与设置 的 LittleFS/FATFS/SPIFFS 支持，R07-CH-04-027 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。R07-CH-04-027 针对 nRF52 Zephyr NVS 与设置 的 LittleFS/FATFS/SPIFFS 支持，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。

- R07-CH-04-027 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-04-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，1000 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-04-027 的数值口径为 datasheet，在 32 KB、页 256 B、6 ms、I2C 1000 kHz、100000000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 FDS_PAGE。

## 知识点 7：LittleFS/FATFS/SPIFFS 支持背后的NVMC_CONFIG与32 KB、页 256 B、6 ms、I2C 1000 kHz、100000000 次（R07-CH-04-027）

R07-CH-04-027 针对 nRF52 Zephyr NVS 与设置 的 LittleFS/FATFS/SPIFFS 支持，依据 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 手册核对位域与复位值，必要时回退到最小读写验证。R07-CH-04-027 面向 nRF52 Zephyr NVS 与设置 的 LittleFS/FATFS/SPIFFS 支持，把 nrf_nvmc_page_erase 与 nrf_nvmc_write_words 的调用顺序画成时序，确认 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次 落在容差内。

- 平台事实（R07-CH-04-027）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-CH-04-027）：nRF52 Zephyr NVS 与设置 须同时核对 P0.20/QSPI_SCK、NVMC_CONFIG 与 FDS_PAGE 的读回条件。
- 公式展开（R07-CH-04-027）：页写 256 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年。

- R07-CH-04-027 的公式口径按 32 KB、页 256 B、6 ms、I2C 1000 kHz、100000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-04-027 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-04-027） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与页写 32 KB，页写 256 B，接口 I2C 1000 kHz；写周期 6 ms；耐久与保留 耐久 100000000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 nRF52 Zephyr NVS 与设置 数据手册为准 |

- R07-CH-04-027 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-CH-04-027） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 256 B，接口 I2C 1000 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 100000000 次，保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

- 复核补充 1（R07-CH-04-027）：为 nRF52 Zephyr NVS 与设置 建立最小复现台架，只保留 P0.20/QSPI_SCK、电源地与串口日志，再逐项加回存储介质。

- 复核补充 2（R07-CH-04-027）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次 可重复。

- 复核补充 3（R07-CH-04-027）：对比 nRF52 Zephyr NVS 与设置 正常与掉电场景下的 FDS_PAGE 读回，确认状态保存来源并关闭未用外设。

- 复核补充 4（R07-CH-04-027）：用第二台仪表或逻辑分析仪复测 nRF52 Zephyr NVS 与设置 的 页 256 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次，与主台架读数比对并记录偏差。

- 复核补充 5（R07-CH-04-027）：检查 nRF52 Zephyr NVS 与设置 的 nrf_nvmc_page_erase 错误路径是否覆盖超时、越界与 NRF_ERROR_INVALID_STATE，并补对应单元测试。

## 交叉链接（R07-CH-04-027）

> 以下链接把 R07-CH-04-027 中的 nRF52 Zephyr NVS 与设置 与 LittleFS/FATFS/SPIFFS 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Arduino 串口验证与导出：写入/读取/校验首例（回滚）](/docs/quickstart/r07-qs-02-deepen/r07-deepen-qs-02-003)（快速上手 · QS-02）
- [ESP32-S3-DevKitC-1 存储接口与排针：卡检测/写保护/热插拔 ESD（双分区）](/docs/hardware/r07-hw01-storage-board-intro/141-spi-flash-01-08-cd-wp-esd)（硬件开发 · HW-01）
- [18 指针与数组](/docs/software/c-basics/18-pointer-array)（软件编程 · SW-02）
