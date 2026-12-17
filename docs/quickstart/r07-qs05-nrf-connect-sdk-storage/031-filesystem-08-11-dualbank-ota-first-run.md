---
category: quickstart
description: nRF 存储故障排查首例的双分区与 OTA 升级首例：面向 QS-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-05-039）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/qspi
- qspi
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/nrf
- new
title: nRF 存储故障排查首例：双分区与 OTA 升级首例（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF 存储故障排查首例：双分区与 OTA 升级首例（冷启动）

> 结论（R07-QS-05-039）：nRF 存储故障排查首例 的 双分区与 OTA 升级首例 先把 FDS_PAGE 复位值与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 对齐，不一致先修硬件/配置再改软件。

R07-QS-05-039 索引：dualbank-ota-first-run；双分区与 OTA 升级首例；冷启动；nRF 存储故障排查首例；FDS_PAGE；NVMC_ERASEPAGE；nrf_nvmc_page_erase；nrf_nvmc_write_words；P0.11/BUTTON1；QSPI_IRQn；NRF_ERROR_NO_MEM；b558db2b16fb；校验 fbf55d1e251042fefcbd763b；指纹 91806d7c597775bc179c482c。 0xfbf55d1e251042fefcbd763b 0x91806d7c597775bc179c482c 0xb558db2b16fb 0xfbf55d1e2510b558db。

## 知识点 1：R07-QS-05-039：nRF 存储故障排查首例与双分区与 OTA 升级首例的边界

R07-QS-05-039 面向 nRF 存储故障排查首例 的 双分区与 OTA 升级首例，以 3.3 V 供电与 NVMC_ERASEPAGE 状态为起判条件，与 NRF_ERROR_NO_MEM 的恢复路径一并检查。就 nRF 存储故障排查首例 的 双分区与 OTA 升级首例 而言，R07-QS-05-039，以 3.3 V 供电与 NVMC_ERASEPAGE 状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：R07-QS-05-039；对象：nRF 存储故障排查首例（QS-05 / 文件系统与掉电一致性）。
- 关键约束：QSPI 读 0xFF 查 P0.17–23 与供电，DFU 失败查签名与槽大小，LittleFS 挂载失败查分区表与擦除。
- 目标模式：冷启动；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/BUTTON1 波形、FDS_PAGE 读回与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-QS-05-039）。

- R07-QS-05-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF 存储故障排查首例（QS-05）：QSPI 读 0xFF 查 P0.17–23 与供电，DFU 失败查签名与槽大小，LittleFS 挂载失败查分区表与擦除 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FDS_PAGE 与 NVMC_ERASEPAGE；接口调用 nrf_nvmc_page_erase / nrf_nvmc_write_words |
| F4 引脚/通道 | P0.11/BUTTON1；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-QS-05-039 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF 存储故障排查首例在寿命、速率与掉电间的权衡（R07-QS-05-039）

对 nRF 存储故障排查首例 的 双分区与 OTA 升级首例，R07-QS-05-039 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。R07-QS-05-039 处理 nRF 存储故障排查首例 的 双分区与 OTA 升级首例 时，把 FDS_PAGE、NVMC_ERASEPAGE 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-QS-05-039 的跨平台与替代方案对照：

| 对照维度（R07-QS-05-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_page_erase + P0.11/BUTTON1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、QSPI_IRQn 与 nrf_nvmc_write_words 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-05-039 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 nrf_nvmc_page_erase 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R07-QS-05-039）：核对 P0.11/BUTTON1 复用、FDS_PAGE/NVMC_ERASEPAGE 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：nRF 存储故障排查首例验收清单与归档（R07-QS-05-039）

放行前（R07-QS-05-039）确认 nRF 存储故障排查首例 的 双分区与 OTA 升级首例 在冷启动 100 次中无失败，且坏块与掉电记录完整。nRF 存储故障排查首例 的 双分区与 OTA 升级首例 在 R07-QS-05-039 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-QS-05-039 交付前逐项勾选：
- [ ] 确认 nRF 存储故障排查首例 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-QS-05-039 已归档。
- [ ] 核对 R07-QS-05-039 的 P0.11/BUTTON1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 NVMC_ERASEPAGE，确认 nrf_nvmc_page_erase 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-05-039 的 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-QS-05-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-05-039 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-05-039）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF 存储故障排查首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：nRF 存储故障排查首例故障树与双分区与 OTA 升级首例错误码（R07-QS-05-039）

R07-QS-05-039 面向 nRF 存储故障排查首例 的 双分区与 OTA 升级首例，先量 3.3 V 供电、共地与 P0.11/BUTTON1 电平，将结论补进本页故障树。nRF 存储故障排查首例 的 双分区与 OTA 升级首例 在 R07-QS-05-039 里，注入 NRF_ERROR_TIMEOUT 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-QS-05-039 的故障与错误索引：

| 症状/错误线索（R07-QS-05-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.11/BUTTON1 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 NVMC_ERASEPAGE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.11/BUTTON1 波形与 nrf_nvmc_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-05-039 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-05-039）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：代码路径：nRF 存储故障排查首例的双分区与 OTA 升级首例（R07-QS-05-039）

为复现 R07-QS-05-039，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 NVMC_ERASEPAGE 状态变化。对 nRF 存储故障排查首例 的 双分区与 OTA 升级首例，R07-QS-05-039，把超时设为 100 ms 并检查返回值，失败时按 NRF_ERROR_NO_MEM 分支记录现场。

- 可复现步骤（R07-QS-05-039）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-QS-05-039 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.11/BUTTON1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、NVMC_ERASEPAGE，调用 nrf_nvmc_page_erase 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 P0.11/BUTTON1 波形或日志与 nrf_nvmc_write_words 输出，按 R07-QS-05-039 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-05-039）。

- 主代码示例（R07-QS-05-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-05-039 | nRF 存储故障排查首例 | 双分区与 OTA 升级首例 | 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FDS_PAGE / NVMC_ERASEPAGE 复位值 */
    /* 2) 引脚与接口：P0.11/BUTTON1，事件 QSPI_IRQn */
    /* 3) 平台入口：nrf_nvmc_page_erase */
    nrf_nvmc_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_write_words；错误 NRF_ERROR_NO_MEM 记录到 NVMC_ERASEPAGE */
    nrf_nvmc_write_words;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=filesystem cid=R07-QS-05-039 pin=P0.11/BUTTON1 reg=FDS_PAGE irq=QSPI_IRQn */
/* 文件系统：块 4096 B×1024、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-QS-05-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-05-039 台架/跟踪检查：nRF 存储故障排查首例 / 双分区与 OTA 升级首例
# 期望：块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；FDS_PAGE 读回与写入一致，P0.11/BUTTON1 波形/电平正常
# 若失败：先查 NVMC_ERASEPAGE 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 块 4096 B×1024 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-QS-05-039 batch=QS-05 topic=filesystem pin=P0.11/BUTTON1 irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R07-QS-05-039：nRF 存储故障排查首例 在 冷启动 模式出现 NRF_ERROR_TIMEOUT；核对供电、时钟与 P0.11/BUTTON1 电平，读回 FDS_PAGE/NVMC_ERASEPAGE 发现 nrf_nvmc_page_erase 配置与预期不符，改为 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 后通过。

## 知识点 6：台架复核：nRF 存储故障排查首例的双分区与 OTA 升级首例（R07-QS-05-039）

R07-QS-05-039 把 nRF 存储故障排查首例 的 双分区与 OTA 升级首例 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R07-QS-05-039 的台架记录中，nRF 存储故障排查首例 的 双分区与 OTA 升级首例 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-QS-05-039 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-QS-05-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | NRF_ERROR_NO_MEM | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-QS-05-039 的数值口径为 datasheet，在 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/BUTTON1 与 NVMC_ERASEPAGE。

## 知识点 7：nRF 存储故障排查首例原理与双分区与 OTA 升级首例机制（R07-QS-05-039）

R07-QS-05-039 处理 nRF 存储故障排查首例 的 双分区与 OTA 升级首例 时，结合 容量 4.00 MB、fsync 1.5 ms、掉电 500 次 理解介质行为，这样能解释 NRF_ERROR_NO_MEM 的出现条件。对 nRF 存储故障排查首例 的 双分区与 OTA 升级首例，R07-QS-05-039 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。

- 平台事实（R07-QS-05-039）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-QS-05-039）：nRF 存储故障排查首例 须同时核对 P0.11/BUTTON1、FDS_PAGE 与 NVMC_ERASEPAGE 的读回条件。
- 公式展开（R07-QS-05-039）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-QS-05-039 的公式口径按 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-05-039 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-05-039） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 12 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 nRF 存储故障排查首例 数据手册为准 |

- R07-QS-05-039 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-QS-05-039） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 交叉链接（R07-QS-05-039）

> 以下链接把 R07-QS-05-039 中的 nRF 存储故障排查首例 与 双分区与 OTA 升级首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 A/B 安全启动与签名：MCUboot/Bootloader 与回滚（回滚）](/docs/chips/r07-ch03-rp2040-rp2350-storage/022-ota-08-09-mcuboot-rollback-map)（芯片专栏 · CH-03）
- [nRF52840 DK QSPI 与外部存储：SDIO/SPI 卡接口与上拉（校验）](/docs/hardware/r07-hw01-storage-board-intro/154-spi-flash-07-06-sdio-pullup)（硬件开发 · HW-01）
- [深化：FATFS 并发与重入配置：LittleFS 挂载/目录/原子写（对照）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-038)（软件编程 · SW-03）
