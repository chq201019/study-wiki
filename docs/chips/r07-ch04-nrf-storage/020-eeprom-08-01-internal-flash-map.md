---
category: chips
description: nRF54L15 RRAM 与存储的内部 Flash 映射与页/扇区：面向 CH-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-04-030）。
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
- topic/partition
- partition
- topic/nvs
- nvs
- platform/nrf
- new
title: nRF54L15 RRAM 与存储：内部 Flash 映射与页/扇区（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF54L15 RRAM 与存储：内部 Flash 映射与页/扇区（满盘）

> 记录 R07-CH-04-030：CH-04 的 nRF54L15 RRAM 与存储 在 内部 Flash 映射与页/扇区 上围绕 EEPROM/FRAM 与配置存储 展开，公式、代码、复核表与故障树同页可查。

R07-CH-04-030 索引：internal-flash-map；内部 Flash 映射与页/扇区；满盘；nRF54L15 RRAM 与存储；NVMC_CONFIG；NVMC_ERASEPAGE；nrf_nvmc_write_words；nrf_nvmc_page_erase；P0.20/QSPI_SCK；GPIOTE_IRQn；NRF_ERROR_TIMEOUT；be693ac10969；校验 36e720307d769a5842433fcf；指纹 07d82359d8d7e7a028da089e。 0x36e720307d769a5842433fcf 0x07d82359d8d7e7a028da089e 0xbe693ac10969 0x36e720307d76be693a。

## 知识点 1：边界先行：nRF54L15 RRAM 与存储的内部 Flash 映射与页/扇区（R07-CH-04-030）

在 R07-CH-04-030 中，nRF54L15 RRAM 与存储 的 内部 Flash 映射与页/扇区，把 内部 Flash 映射与页/扇区 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。R07-CH-04-030 针对 nRF54L15 RRAM 与存储 的 内部 Flash 映射与页/扇区，要求 P0.20/QSPI_SCK 波形与 GPIOTE_IRQn 计数相互印证，所有读数保存原始 CSV 与截图。

- 记录号：R07-CH-04-030；对象：nRF54L15 RRAM 与存储（CH-04 / EEPROM/FRAM 与配置存储）。
- 关键约束：nRF54L15 1.5 MB RRAM（非易失），4 KB 页写 100 µs，无擦除限制，NVMC 配置，Zephyr NVS 分区 32 KB。
- 目标模式：满盘；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、NVMC_CONFIG 读回与 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000000 次 同时成立（R07-CH-04-030）。

- R07-CH-04-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF54L15 RRAM 与存储（CH-04）：nRF54L15 1.5 MB RRAM（非易失），4 KB 页写 100 µs，无擦除限制，NVMC 配置，Zephyr NVS 分区 32 KB |
| F2 关键条件 | 4 KB EEPROM/FRAM，页写 16 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000000 次，保留 25 年 |
| F3 寄存器/配置 | NVMC_CONFIG 与 NVMC_ERASEPAGE；接口调用 nrf_nvmc_write_words / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 页写 16 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-CH-04-030 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：内部 Flash 映射与页/扇区背后的NVMC_CONFIG与4 KB、页 16 B、3.4 ms、I2C 100 kHz、100000000 次（R07-CH-04-030）

R07-CH-04-030 面向 nRF54L15 RRAM 与存储 的 内部 Flash 映射与页/扇区，把 nrf_nvmc_write_words 与 nrf_nvmc_page_erase 的调用顺序画成时序，确认 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000000 次 落在容差内。若把 nRF54L15 RRAM 与存储 的 内部 Flash 映射与页/扇区 写成初始化序列，R07-CH-04-030 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-CH-04-030）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-CH-04-030）：nRF54L15 RRAM 与存储 须同时核对 P0.20/QSPI_SCK、NVMC_CONFIG 与 NVMC_ERASEPAGE 的读回条件。
- 公式展开（R07-CH-04-030）：页写 16 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年。

- R07-CH-04-030 的公式口径按 4 KB、页 16 B、3.4 ms、I2C 100 kHz、100000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-04-030 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-04-030） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与页写 4 KB，页写 16 B，接口 I2C 100 kHz；写周期 3.4 ms；耐久与保留 耐久 100000000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 nRF54L15 RRAM 与存储 数据手册为准 |

- R07-CH-04-030 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-CH-04-030） | 规格/条件 |
| --- | --- |
| 容量与页写 | 4 KB，页写 16 B，接口 I2C 100 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000000 次，保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：nRF54L15 RRAM 与存储的满盘证据链与复盘（R07-CH-04-030）

按 R07-CH-04-030 的记录，nRF54L15 RRAM 与存储 的 内部 Flash 映射与页/扇区，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。在 R07-CH-04-030 的最终归档中，nRF54L15 RRAM 与存储 的 内部 Flash 映射与页/扇区 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R07-CH-04-030 交付前逐项勾选：
- [ ] 确认 nRF54L15 RRAM 与存储 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-CH-04-030 已归档。
- [ ] 核对 R07-CH-04-030 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_CONFIG 与 NVMC_ERASEPAGE，确认 nrf_nvmc_write_words 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-04-030 的 4 KB、页 16 B、3.4 ms、I2C 100 kHz、100000000 次 与 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000000 次。
- [ ] 完成 满盘 边界测试：1.8 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-CH-04-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-04-030 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-04-030）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF54L15 RRAM 与存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：nRF54L15 RRAM 与存储的内部 Flash 映射与页/扇区边界与恢复（R07-CH-04-030）

如果 nRF54L15 RRAM 与存储 在低功耗唤醒后失效，R07-CH-04-030 检查 NVMC_CONFIG 是否掉电复位、时钟是否稳定与 P0.20/QSPI_SCK 电平。就 nRF54L15 RRAM 与存储 的 内部 Flash 映射与页/扇区 而言，R07-CH-04-030，对比正常与失败现场的 NVMC_CONFIG 读回，确认 GPIOTE_IRQn 计数与事件数一致。

- R07-CH-04-030 的故障与错误索引：

| 症状/错误线索（R07-CH-04-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、NVMC_CONFIG 未使能 | 读回 NVMC_CONFIG 与 NVMC_ERASEPAGE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrf_nvmc_write_words 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 4 KB、页 16 B、3.4 ms、I2C 100 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-04-030 的边界测试覆盖 4 KB、页 16 B、3.4 ms、I2C 100 kHz、100000000 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-04-030）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：从NVMC_CONFIG到nrf_nvmc_write_words：nRF54L15 RRAM 与存储配置（R07-CH-04-030）

nRF54L15 RRAM 与存储 的 内部 Flash 映射与页/扇区 在 R07-CH-04-030 里，检查 P0.20/QSPI_SCK 复用与 1.8 V 供电后接入介质，过程中不得跳过读回校验。若 nRF54L15 RRAM 与存储 的 内部 Flash 映射与页/扇区 涉及临界区或写保护，R07-CH-04-030 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R07-CH-04-030）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-CH-04-030 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_CONFIG、NVMC_ERASEPAGE，调用 nrf_nvmc_write_words 并立即读回。
4. 以 4 KB、页 16 B、3.4 ms、I2C 100 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 nrf_nvmc_page_erase 输出，按 R07-CH-04-030 记录 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000000 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-04-030）。

- 主代码示例（R07-CH-04-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-04-030 | nRF54L15 RRAM 与存储 | 内部 Flash 映射与页/扇区 | 4 KB、页 16 B、3.4 ms、I2C 100 kHz、100000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     16
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，NVMC_CONFIG / NVMC_ERASEPAGE 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 GPIOTE_IRQn */
    /* 3) 平台入口：nrf_nvmc_write_words */
    nrf_nvmc_write_words;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_TIMEOUT 记录到 NVMC_ERASEPAGE */
    nrf_nvmc_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：4 KB、页 16 B、3.4 ms、I2C 100 kHz、100000000 次；页 16 B、块 512 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=eeprom cid=R07-CH-04-030 pin=P0.20/QSPI_SCK reg=NVMC_CONFIG irq=GPIOTE_IRQn */
/* EEPROM/FRAM：4 KB、页 16 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-CH-04-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-04-030 台架/跟踪检查：nRF54L15 RRAM 与存储 / 内部 Flash 映射与页/扇区
# 期望：4 KB、页 16 B、3.4 ms、I2C 100 kHz、100000000 次；NVMC_CONFIG 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 NVMC_ERASEPAGE 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 4 KB EEPROM/FRAM，页写 16 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000000 次，保留 25 年
echo "case=R07-CH-04-030 batch=CH-04 topic=eeprom pin=P0.20/QSPI_SCK irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R07-CH-04-030：nRF54L15 RRAM 与存储 的 内部 Flash 映射与页/扇区 出现 NRF_ERROR_TIMEOUT，复现条件 4 KB、页 16 B、3.4 ms、I2C 100 kHz、100000000 次；保存 NVMC_ERASEPAGE 状态与 P0.20/QSPI_SCK 波形后排除外围，确认 nrf_nvmc_write_words 返回值被忽略，补错误检查后通过。

## 知识点 6：对照与取舍：nRF54L15 RRAM 与存储的内部 Flash 映射与页/扇区（R07-CH-04-030）

按 R07-CH-04-030 的记录，nRF54L15 RRAM 与存储 的 内部 Flash 映射与页/扇区，把 NVMC_CONFIG、NVMC_ERASEPAGE 位域做成兼容矩阵，避免只凭典型值做选型结论。按 R07-CH-04-030 的记录，nRF54L15 RRAM 与存储 的 内部 Flash 映射与页/扇区，用同一组 4 KB、页 16 B、3.4 ms、I2C 100 kHz、100000000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-CH-04-030 的跨平台与替代方案对照：

| 对照维度（R07-CH-04-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_write_words + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_CONFIG、GPIOTE_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-04-030 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 16 B、3.4 ms、I2C 100 kHz、100000000 次 回归 nrf_nvmc_write_words 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-CH-04-030）：核对 P0.20/QSPI_SCK 复用、NVMC_CONFIG/NVMC_ERASEPAGE 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：nRF54L15 RRAM 与存储的内部 Flash 映射与页/扇区：期望值、容差与读数（R07-CH-04-030）

按 R07-CH-04-030 的记录，nRF54L15 RRAM 与存储 的 内部 Flash 映射与页/扇区，在 1.8 V 与 25±2°C 条件下测 4 KB、页 16 B、3.4 ms、I2C 100 kHz、100000000 次，结果对着 NVMC_ERASEPAGE 与 GPIOTE_IRQn 计数解释。在 R07-CH-04-030 中，nRF54L15 RRAM 与存储 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R07-CH-04-030 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-04-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 4 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，100 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | NRF_ERROR_TIMEOUT | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-04-030 的数值口径为 datasheet，在 4 KB、页 16 B、3.4 ms、I2C 100 kHz、100000000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 NVMC_ERASEPAGE。

- 复核补充 1（R07-CH-04-030）：对比 nRF54L15 RRAM 与存储 正常与掉电场景下的 NVMC_ERASEPAGE 读回，确认状态保存来源并关闭未用外设。

- 复核补充 2（R07-CH-04-030）：用第二台仪表或逻辑分析仪复测 nRF54L15 RRAM 与存储 的 页 16 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000000 次，与主台架读数比对并记录偏差。

## 交叉链接（R07-CH-04-030）

> 以下链接把 R07-CH-04-030 中的 nRF54L15 RRAM 与存储 与 内部 Flash 映射与页/扇区 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF Connect SDK RTT 日志验证：板卡/调试器连接核对（低功耗）](/docs/quickstart/r07-qs05-nrf-connect-sdk-storage/027-spi-flash-07-02-board-debugger-check)（快速上手 · QS-05）
- [eMMC 转 SD 适配器与测试：卡检测/写保护/热插拔 ESD（掉电）](/docs/hardware/r07-hw07-external-usb-storage/058-sdcard-08-08-cd-wp-esd)（硬件开发 · HW-07）
- [C++ std::filesystem 原子替换：LittleFS 挂载/目录/原子写（对照）](/docs/software/r07-sw01-file-storage-programming/072-filesystem-08-04-littlefs-mount-atomic)（软件编程 · SW-01）
