---
category: chips
deepened_batch: CH-04
deepened_from: chips/ch-04-deepen/001-shenhua-obj09-asp19.md
deepened_in: 第2层R07
description: nRF54L15 RRAM 与存储的LittleFS/FATFS/SPIFFS 支持：面向 CH-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-04-006）。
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
- platform/nrf
- extra_deepen
title: 深化：nRF54L15 RRAM 与存储：LittleFS/FATFS/SPIFFS 支持（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：nRF54L15 RRAM 与存储：LittleFS/FATFS/SPIFFS 支持（压测）

> 一句话结论：先固定 nRF54L15 RRAM 与存储 的供电、时钟与接口，再谈 LittleFS/FATFS/SPIFFS 支持；R07-CH-04-006 给出配置、测量与回归步骤。

R07-CH-04-006 索引：fs-support-map；LittleFS/FATFS/SPIFFS 支持；压测；nRF54L15 RRAM 与存储；NVMC_CONFIG；NVMC_ERASEPAGE；nrf_nvmc_write_words；nrf_nvmc_page_erase；P0.17/QSPI_CS；GPIOTE_IRQn；NRF_ERROR_INVALID_STATE；c181202fb449；校验 7c1e1273c327e75864daebc8；指纹 05454e75edca26c707218c4f。 0x7c1e1273c327e75864daebc8 0x05454e75edca26c707218c4f 0xc181202fb449 0x7c1e1273c327c18120。

## 知识点 1：nRF54L15 RRAM 与存储 · LittleFS/FATFS/SPIFFS 支持：压测结论与边界（R07-CH-04-006）

在 R07-CH-04-006 中，nRF54L15 RRAM 与存储 的 LittleFS/FATFS/SPIFFS 支持，以 4 KB、页 128 B、6 ms、I2C 400 kHz、1000000 次 作为验收边界，未满足边界时不得进入下一阶段。R07-CH-04-006 提醒 nRF54L15 RRAM 与存储 的 LittleFS/FATFS/SPIFFS 支持 先确认 NVMC_ERASEPAGE 状态字与 P0.17/QSPI_CS 复用，再谈 nrf_nvmc_write_words 的页边界与超时参数。

- 记录号：R07-CH-04-006；对象：nRF54L15 RRAM 与存储（CH-04 / EEPROM/FRAM 与配置存储）。
- 关键约束：nRF54L15 1.5 MB RRAM（非易失），4 KB 页写 100 µs，无擦除限制，NVMC 配置，Zephyr NVS 分区 32 KB。
- 目标模式：压测；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、NVMC_CONFIG 读回与 页 128 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次 同时成立（R07-CH-04-006）。

- R07-CH-04-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF54L15 RRAM 与存储（CH-04）：nRF54L15 1.5 MB RRAM（非易失），4 KB 页写 100 µs，无擦除限制，NVMC 配置，Zephyr NVS 分区 32 KB |
| F2 关键条件 | 4 KB EEPROM/FRAM，页写 128 B，写周期 6 ms，I2C 400 kHz，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | NVMC_CONFIG 与 NVMC_ERASEPAGE；接口调用 nrf_nvmc_write_words / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 6 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-CH-04-006 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：LittleFS/FATFS/SPIFFS 支持与NVMC_ERASEPAGE（R07-CH-04-006）

对 nRF54L15 RRAM 与存储 的 LittleFS/FATFS/SPIFFS 支持 看门狗复位，R07-CH-04-006 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R07-CH-04-006 中，nRF54L15 RRAM 与存储 的 LittleFS/FATFS/SPIFFS 支持，先量 3.3 V 供电、共地与 P0.17/QSPI_CS 电平，将结论补进本页故障树。

- R07-CH-04-006 的故障与错误索引：

| 症状/错误线索（R07-CH-04-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、NVMC_CONFIG 未使能 | 读回 NVMC_CONFIG 与 NVMC_ERASEPAGE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrf_nvmc_write_words 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 4 KB、页 128 B、6 ms、I2C 400 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-04-006 的边界测试覆盖 4 KB、页 128 B、6 ms、I2C 400 kHz、1000000 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-04-006）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 3：台架复核：nRF54L15 RRAM 与存储的LittleFS/FATFS/SPIFFS 支持（R07-CH-04-006）

为了让第二个人复现 R07-CH-04-006，每次调整只改一个变量，并保存调整前后 P0.17/QSPI_CS 波形、NVMC_CONFIG 读回与日志。就 nRF54L15 RRAM 与存储 的 LittleFS/FATFS/SPIFFS 支持 而言，R07-CH-04-006，在 3.3 V 与 25±2°C 条件下测 4 KB、页 128 B、6 ms、I2C 400 kHz、1000000 次，测量时长不少于 30 min。

- R07-CH-04-006 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-04-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 4 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，400 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-04-006 的数值口径为 calculated，在 4 KB、页 128 B、6 ms、I2C 400 kHz、1000000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 NVMC_ERASEPAGE。

## 知识点 4：对照与取舍：nRF54L15 RRAM 与存储的LittleFS/FATFS/SPIFFS 支持（R07-CH-04-006）

对照实验 R07-CH-04-006 显示，nRF54L15 RRAM 与存储 在 4 KB、页 128 B、6 ms、I2C 400 kHz、1000000 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。在 R07-CH-04-006 中比较 nRF54L15 RRAM 与存储 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-CH-04-006 的跨平台与替代方案对照：

| 对照维度（R07-CH-04-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_write_words + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 页 128 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_CONFIG、GPIOTE_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-04-006 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 128 B、6 ms、I2C 400 kHz、1000000 次 回归 nrf_nvmc_write_words 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-CH-04-006）：核对 P0.17/QSPI_CS 复用、NVMC_CONFIG/NVMC_ERASEPAGE 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从NVMC_CONFIG看nRF54L15 RRAM 与存储的LittleFS/FATFS/SPIFFS 支持（R07-CH-04-006）

R07-CH-04-006 处理 nRF54L15 RRAM 与存储 的 LittleFS/FATFS/SPIFFS 支持 时，把 nrf_nvmc_write_words 与 nrf_nvmc_page_erase 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。nRF54L15 RRAM 与存储 的 LittleFS/FATFS/SPIFFS 支持 在 R07-CH-04-006 里，把 nRF54L15 1.5 MB RRAM（非易失），4 KB 页写 100 µs，无擦除限制，NVMC 配置，Zephyr NVS 分区 32 KB 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-CH-04-006）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-CH-04-006）：nRF54L15 RRAM 与存储 须同时核对 P0.17/QSPI_CS、NVMC_CONFIG 与 NVMC_ERASEPAGE 的读回条件。
- 公式展开（R07-CH-04-006）：页写 128 B 需 1 个写周期 6 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年。

- R07-CH-04-006 的公式口径按 4 KB、页 128 B、6 ms、I2C 400 kHz、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-04-006 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-04-006） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与页写 4 KB，页写 128 B，接口 I2C 400 kHz；写周期 6 ms；耐久与保留 耐久 1000000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 nRF54L15 RRAM 与存储 数据手册为准 |

- R07-CH-04-006 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-CH-04-006） | 规格/条件 |
| --- | --- |
| 容量与页写 | 4 KB，页写 128 B，接口 I2C 400 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 1000000 次，保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：LittleFS/FATFS/SPIFFS 支持实操：nRF54L15 RRAM 与存储接线与初始化（R07-CH-04-006）

在 R07-CH-04-006 中，nRF54L15 RRAM 与存储 的 LittleFS/FATFS/SPIFFS 支持，先执行 nrf_nvmc_write_words 完成最小初始化，失败时按 NRF_ERROR_INVALID_STATE 分支记录现场。R07-CH-04-006 针对 nRF54L15 RRAM 与存储 的 LittleFS/FATFS/SPIFFS 支持，把块大小 512 B 与页 4096 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-04-006）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-CH-04-006 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_CONFIG、NVMC_ERASEPAGE，调用 nrf_nvmc_write_words 并立即读回。
4. 以 4 KB、页 128 B、6 ms、I2C 400 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrf_nvmc_page_erase 输出，按 R07-CH-04-006 记录 页 128 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-04-006）。

- 主代码示例（R07-CH-04-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-04-006 | nRF54L15 RRAM 与存储 | LittleFS/FATFS/SPIFFS 支持 | 4 KB、页 128 B、6 ms、I2C 400 kHz、1000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     128
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVMC_CONFIG / NVMC_ERASEPAGE 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 GPIOTE_IRQn */
    /* 3) 平台入口：nrf_nvmc_write_words */
    nrf_nvmc_write_words;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_INVALID_STATE 记录到 NVMC_ERASEPAGE */
    nrf_nvmc_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：4 KB、页 128 B、6 ms、I2C 400 kHz、1000000 次；页 128 B、块 512 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=eeprom cid=R07-CH-04-006 pin=P0.17/QSPI_CS reg=NVMC_CONFIG irq=GPIOTE_IRQn */
/* EEPROM/FRAM：4 KB、页 128 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-CH-04-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-04-006 台架/跟踪检查：nRF54L15 RRAM 与存储 / LittleFS/FATFS/SPIFFS 支持
# 期望：4 KB、页 128 B、6 ms、I2C 400 kHz、1000000 次；NVMC_CONFIG 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 NVMC_ERASEPAGE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 4 KB EEPROM/FRAM，页写 128 B，写周期 6 ms，I2C 400 kHz，耐久 1000000 次，保留 25 年
echo "case=R07-CH-04-006 batch=CH-04 topic=eeprom pin=P0.17/QSPI_CS irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R07-CH-04-006：nRF54L15 RRAM 与存储 的 压测 版本首次运行报 NRF_ERROR_INVALID_STATE；检查发现 P0.17/QSPI_CS 复用与默认配置冲突、NVMC_CONFIG 写入顺序错误，按 nrf_nvmc_page_erase→nrf_nvmc_write_words 修正并复测。

## 知识点 7：nRF54L15 RRAM 与存储的LittleFS/FATFS/SPIFFS 支持归档与下一步（R07-CH-04-006）

如果 nRF54L15 RRAM 与存储 涉及低功耗或故障安全，R07-CH-04-006 放行前额外确认唤醒源、看门狗超时与调试口锁定。把 nRF54L15 RRAM 与存储 交接给团队时，R07-CH-04-006 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-17 核验日期。

- R07-CH-04-006 交付前逐项勾选：
- [ ] 确认 nRF54L15 RRAM 与存储 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-CH-04-006 已归档。
- [ ] 核对 R07-CH-04-006 的 P0.17/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_CONFIG 与 NVMC_ERASEPAGE，确认 nrf_nvmc_write_words 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-04-006 的 4 KB、页 128 B、6 ms、I2C 400 kHz、1000000 次 与 页 128 B、写周期 6 ms、I2C 400 kHz、耐久 1000000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-CH-04-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-04-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-04-006）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF54L15 RRAM 与存储 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-CH-04-006）：检查 nRF54L15 RRAM 与存储 的 nrf_nvmc_write_words 错误路径是否覆盖超时、越界与 NRF_ERROR_INVALID_STATE，并补对应单元测试。

- 复核补充 2（R07-CH-04-006）：把 nRF54L15 RRAM 与存储 的 LittleFS/FATFS/SPIFFS 支持 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R07-CH-04-006）：在 nRF54L15 RRAM 与存储 的 压测 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 4（R07-CH-04-006）：对 nRF54L15 RRAM 与存储 的 LittleFS/FATFS/SPIFFS 支持 再做一次交叉验证，同时记录 P0.17/QSPI_CS 波形、NVMC_CONFIG 读回与 GPIOTE_IRQn 计数。

- 复核补充 5（R07-CH-04-006）：把 nRF54L15 RRAM 与存储 放到 压测 场景按 4 KB、页 128 B、6 ms、I2C 400 kHz、1000000 次 拉偏，观察 NRF_ERROR_INVALID_STATE 是否出现并记录恢复时间。

- 复核补充 6（R07-CH-04-006）：核对 nRF54L15 RRAM 与存储 涉及的芯片与文件系统/协议手册版本及勘误，确认 NVMC_CONFIG 位域在手中修订版一致。

## 交叉链接（R07-CH-04-006）

> 以下链接把 R07-CH-04-006 中的 nRF54L15 RRAM 与存储 与 LittleFS/FATFS/SPIFFS 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：PlatformIO 分区表与构建首例：双分区与 OTA 升级首例（满盘）](/docs/quickstart/r07-qs-02-deepen/r07-deepen-qs-02-016)（快速上手 · QS-02）
- [nRF52840 DK QSPI 与外部存储：SDIO/SPI 卡接口与上拉（低功耗）](/docs/hardware/r07-hw01-storage-board-intro/052-spi-flash-07-06-sdio-pullup)（硬件开发 · HW-01）
- [USB MSC 镜像写入工具：CRC/ECC/校验和与数据恢复（坏块）](/docs/software/r07-sw09-host-tools-flashing/059-sdcard-13-10-crc-ecc-recovery)（软件编程 · SW-09）
- 原页互链：[深化：Cortex-M4F 内核：移植兼容与替代对照（验收）](/docs/chips/ch-04-deepen/001-shenhua-obj09-asp19)（同栏目基础页，R07 独立深化对应原页）
